#!/usr/bin/env python3
"""
Sample data script to populate the code snippets database
"""
import os
import sys
import argparse
import ast
import json
import tempfile
import subprocess

sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from backend.main import app
from backend.models.snippet import CodeSnippet
from backend.database import db

def validate_snippet(snippet):
    """
    Validates a code snippet based on its language.
    Returns (bool, str) for (is_valid, message).
    """
    lang = snippet.get('language', '').lower()
    code = snippet.get('code', '')

    if not code.strip():
        return False, "Code is empty."

    try:
        if lang == 'python':
            ast.parse(code)
            return True, "Valid"

        elif lang == 'javascript':
            # Use Node.js to check syntax, as it's the most reliable way.
            # It requires Node.js to be installed on the system.
            tmp_path = ''
            try:
                # Use .mjs to ensure Node.js treats the file as an ES Module
                with tempfile.NamedTemporaryFile(mode='w+', delete=False, suffix='.mjs') as tmp:
                    tmp.write(code)
                    tmp_path = tmp.name
                
                # node --check exits with 0 on success and non-zero on failure.
                subprocess.run(['node', '--check', tmp_path], check=True, capture_output=True, text=True)
                return True, "Valid"
            except FileNotFoundError:
                # Node.js is not installed or not in PATH, fallback to skipping validation
                print("   -> Warning: Node.js not found. Skipping JavaScript syntax validation.")
                return True, "Valid (skipped)"
            except subprocess.CalledProcessError as e:
                # The command failed. If it's a React snippet with a JSX-related
                # syntax error, we'll bypass it. This is a workaround because
                # we don't have a JSX transformer in this script.
                if snippet.get('library') == 'React' and "Unexpected token '<'" in e.stderr:
                    print(f"   -> Info: Bypassing JSX syntax check for '{snippet.get('title', 'Untitled')}'.")
                    return True, "Valid (JSX)"
                
                # Otherwise, it's a real syntax error
                return False, f"Validation failed: {e.stderr.strip()}"
            finally:
                if tmp_path and os.path.exists(tmp_path):
                    os.remove(tmp_path)
                
        elif lang == 'json':
            json.loads(code)
            return True, "Valid"

        elif lang == 'css':
            # Basic check for balanced curly braces
            if code.count('{') != code.count('}'):
                raise ValueError("Mismatched curly braces.")
            return True, "Valid"

        elif lang == 'sql':
            # No reliable validator for generic SQL, so we'll assume it's correct
            return True, "Valid"
            
        return True, "Valid (no validator for this language)"

    except Exception as e:
        # Truncate long error messages
        error_str = str(e)
        if len(error_str) > 150:
            error_str = error_str[:150] + '...'
        return False, f"Validation failed for language '{lang}': {error_str}"


def create_sample_snippets(dry_run=False):
    """Create sample code snippets, with validation and dry-run mode"""
    
    sample_snippets = [
        {
            'title': 'Async/Await API Call',
            'description': 'Make HTTP requests using async/await pattern with proper error handling',
            'code': '''const fetchData = async (url) => {
  try {
    const response = await fetch(url);
    if (!response.ok) {
      throw new Error(`HTTP error! status: ${response.status}`);
    }
    const data = await response.json();
    return data;
  } catch (error) {
    console.error('Fetch error:', error);
    throw error;
  }
};''',
            'language': 'JavaScript',
            'library': 'Fetch API',
            'use_case': 'API calls',
            'tags': 'async,await,fetch,error-handling,http',
            'implementation_notes': 'Always include error handling and check response.ok before parsing JSON'
        },
        {
            'title': 'React useState Hook',
            'description': 'Basic state management in React functional components',
            'code': '''import React, { useState } from 'react';

function Counter() {
  const [count, setCount] = useState(0);

  const increment = () => setCount(count + 1);
  const decrement = () => setCount(count - 1);

  return (
    <div>
      <p>Count: {count}</p>
      <button onClick={increment}>+</button>
      <button onClick={decrement}>-</button>
    </div>
  );
}''',
            'language': 'JavaScript',
            'library': 'React',
            'use_case': 'state management',
            'tags': 'react,hooks,useState,state,functional-component',
            'implementation_notes': 'useState returns an array with current state and setter function'
        },
        {
            'title': 'Python List Comprehension',
            'description': 'Create lists using concise comprehension syntax',
            'code': '''# Basic list comprehension
squares = [x**2 for x in range(10)]

# With condition
even_squares = [x**2 for x in range(10) if x % 2 == 0]

# Nested comprehension
matrix = [[i*j for j in range(3)] for i in range(3)]

# Dictionary comprehension
word_lengths = {word: len(word) for word in ['hello', 'world', 'python']}''',
            'language': 'Python',
            'library': None,
            'use_case': 'data processing',
            'tags': 'python,list-comprehension,functional-programming,data-processing',
            'implementation_notes': 'More readable and often faster than traditional for loops'
        },
        {
            'title': 'Express.js Route Handler',
            'description': 'Basic Express.js route with middleware and error handling',
            'code': '''const express = require('express');
const app = express();

// Middleware
app.use(express.json());

// Route handler
app.get('/api/users/:id', async (req, res) => {
  try {
    const userId = req.params.id;
    const user = await getUserById(userId);
    
    if (!user) {
      return res.status(404).json({ error: 'User not found' });
    }
    
    res.json(user);
  } catch (error) {
    console.error(error);
    res.status(500).json({ error: 'Internal server error' });
  }
});''',
            'language': 'JavaScript',
            'library': 'Express.js',
            'use_case': 'API development',
            'tags': 'express,nodejs,api,middleware,error-handling,routes',
            'implementation_notes': 'Always include error handling and appropriate HTTP status codes'
        },
        {
            'title': 'CSS Flexbox Layout',
            'description': 'Common flexbox patterns for responsive layouts',
            'code': '''.container {
  display: flex;
  flex-direction: row;
  justify-content: space-between;
  align-items: center;
  gap: 1rem;
}

/* Responsive flex */
.responsive-flex {
  display: flex;
  flex-wrap: wrap;
  gap: 1rem;
}

.responsive-flex > * {
  flex: 1 1 300px; /* grow, shrink, basis */
}

/* Center content */
.center {
  display: flex;
  justify-content: center;
  align-items: center;
  min-height: 100vh;
}''',
            'language': 'CSS',
            'library': None,
            'use_case': 'layout',
            'tags': 'css,flexbox,layout,responsive,centering',
            'implementation_notes': 'Use gap property for consistent spacing between flex items'
        },
        {
            'title': 'Python Flask API Endpoint',
            'description': 'RESTful API endpoint with JSON response and error handling',
            'code': '''from flask import Flask, jsonify, request
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

@app.route('/api/data', methods=['GET', 'POST'])
def handle_data():
    if request.method == 'GET':
        try:
            data = get_all_data()
            return jsonify({'success': True, 'data': data})
        except Exception as e:
            return jsonify({'success': False, 'error': str(e)}), 500
    
    elif request.method == 'POST':
        try:
            payload = request.get_json()
            result = create_data(payload)
            return jsonify({'success': True, 'data': result}), 201
        except Exception as e:
            return jsonify({'success': False, 'error': str(e)}), 400''',
            'language': 'Python',
            'library': 'Flask',
            'use_case': 'API development',
            'tags': 'python,flask,api,rest,json,cors,error-handling',
            'implementation_notes': 'Include CORS for frontend integration and proper HTTP status codes'
        },
        {
            'title': 'React useEffect Hook',
            'description': 'Side effects and lifecycle management in React',
            'code': '''import React, { useState, useEffect } from 'react';

function DataComponent() {
  const [data, setData] = useState(null);
  const [loading, setLoading] = useState(true);

  // Effect with cleanup
  useEffect(() => {
    let isMounted = true;

    const fetchData = async () => {
      try {
        const response = await fetch('/api/data');
        const result = await response.json();
        
        if (isMounted) {
          setData(result);
          setLoading(false);
        }
      } catch (error) {
        if (isMounted) {
          console.error(error);
          setLoading(false);
        }
      }
    };

    fetchData();

    // Cleanup function
    return () => {
      isMounted = false;
    };
  }, []); // Empty dependency array = run once

  if (loading) return <div>Loading...</div>;
  return <div>{JSON.stringify(data)}</div>;
}''',
            'language': 'JavaScript',
            'library': 'React',
            'use_case': 'data fetching',
            'tags': 'react,hooks,useEffect,lifecycle,cleanup,async,data-fetching',
            'implementation_notes': 'Always include cleanup to prevent memory leaks and race conditions'
        },
        {
            'title': 'SQL JOIN Query',
            'description': 'Common SQL JOIN patterns for relational data',
            'code': '''-- Inner join
SELECT u.name, p.title, p.created_at
FROM users u
INNER JOIN posts p ON u.id = p.user_id
WHERE u.active = true;

-- Left join with null check
SELECT u.name, COUNT(p.id) as post_count
FROM users u
LEFT JOIN posts p ON u.id = p.user_id
GROUP BY u.id, u.name
ORDER BY post_count DESC;

-- Multiple joins
SELECT u.name, p.title, c.content
FROM users u
INNER JOIN posts p ON u.id = p.user_id
INNER JOIN comments c ON p.id = c.post_id
WHERE p.published = true;''',
            'language': 'SQL',
            'library': None,
            'use_case': 'database',
            'tags': 'sql,join,inner-join,left-join,database,query',
            'implementation_notes': 'Use appropriate JOIN type based on data requirements (INNER, LEFT, RIGHT, FULL OUTER)'
        },
        {
            'title': 'Pandas DataFrame Creation',
            'description': 'Create Pandas DataFrame from various data sources',
            'code': '''import pandas as pd

# From dictionary
data = {'col1': [1, 2], 'col2': [3, 4]}
df1 = pd.DataFrame(data)

# From list of lists
data_list = [['Alex', 10], ['Bob', 12], ['Clarke', 13]]
df2 = pd.DataFrame(data_list, columns=['Name', 'Age'])

# From CSV
# df3 = pd.read_csv('data.csv')''',
            'language': 'Python',
            'library': 'Pandas',
            'use_case': 'data analysis',
            'tags': 'python,pandas,dataframe,data-science',
            'implementation_notes': 'The most common way to create a DataFrame is from a file like a CSV or Excel sheet.'
        },
        {
            'title': 'Python Class and Object',
            'description': 'Basic class definition, constructor, and methods',
            'code': '''class Dog:
    # Class attribute
    species = "Canis familiaris"

    # Initializer / Instance attributes
    def __init__(self, name, age):
        self.name = name
        self.age = age

    # Instance method
    def description(self):
        return f"{self.name} is {self.age} years old"

    # Another instance method
    def speak(self, sound):
        return f"{self.name} says {sound}"

# Instantiate the Dog class
my_dog = Dog("Buddy", 5)
print(my_dog.description())
print(my_dog.speak("Woof"))''',
            'language': 'Python',
            'library': None,
            'use_case': 'object-oriented programming',
            'tags': 'python,oop,class,object,constructor,methods',
            'implementation_notes': 'The __init__ method is a constructor that is called when an object is created.'
        }
    ]

    print("Starting snippet processing...")
    valid_snippets_count = 0
    
    for snippet_data in sample_snippets:
        title = snippet_data.get('title', 'Untitled')
        is_valid, message = validate_snippet(snippet_data)

        if not is_valid:
            print(f"❌ Snippet '{title}' is INVALID: {message}")
            continue

        print(f"✅ Snippet '{title}' is VALID.")
        
        if dry_run:
            continue

        existing_snippet = CodeSnippet.query.filter_by(title=title).first()
        if existing_snippet:
            print(f"   -> Skipping '{title}' (already exists).")
            continue

        snippet = CodeSnippet(
            title=title,
            description=snippet_data.get('description'),
            code=snippet_data.get('code'),
            language=snippet_data.get('language'),
            library=snippet_data.get('library'),
            use_case=snippet_data.get('use_case'),
            tags=snippet_data.get('tags'),
            implementation_notes=snippet_data.get('implementation_notes')
        )
        db.session.add(snippet)
        valid_snippets_count += 1
        print(f"   -> Queued '{title}' for addition.")

    if dry_run:
        print("\n[Dry Run Mode] No changes were committed to the database.")
    else:
        if valid_snippets_count > 0:
            print(f"\nCommitting {valid_snippets_count} new valid snippets to the database...")
            db.session.commit()
            print("✅ Successfully committed changes.")
        else:
            print("\nNo new valid snippets to add to the database.")

def main():
    parser = argparse.ArgumentParser(description="Populate the database with sample code snippets.")
    parser.add_argument('--dry-run', action='store_true', help="Validate snippets without saving to the database.")
    args = parser.parse_args()

    with app.app_context():
        create_sample_snippets(dry_run=args.dry_run)

if __name__ == '__main__':
    # Keep original snippet data inside the __main__ block or accessible to create_sample_snippets
    main()

