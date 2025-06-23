import React, { useState, useEffect, useRef } from 'react';
import './styles/DropDownMenu.css';

const DropDownMenu = ({ label, options, onSelect, isMulti, value }) => {
    const [isOpen, setIsOpen] = useState(false);
    const dropdownRef = useRef(null);

    const toggleDropdown = () => setIsOpen(!isOpen);

    const handleOptionClick = (option) => {
        if (!isMulti) {
            onSelect(option);
            setIsOpen(false);
        } else {
            const currentValue = value || [];
            const isSelected = currentValue.some(item => item.value === option.value);
            const newSelection = isSelected
                ? currentValue.filter(item => item.value !== option.value)
                : [...currentValue, option];
            onSelect(newSelection);
        }
    };

    const handleClickOutside = (event) => {
        if (dropdownRef.current && !dropdownRef.current.contains(event.target)) {
            setIsOpen(false);
        }
    };

    useEffect(() => {
        document.addEventListener('mousedown', handleClickOutside);
        return () => {
            document.removeEventListener('mousedown', handleClickOutside);
        };
    }, []);

    const getDisplay = () => {
        if (isMulti) {
            if (!value || value.length === 0) return label;
            if (value.length === 1) return value[0].label;
            return `${value.length} selected`;
        }
        return value ? value.label : label;
    };

    return (
        <div className="dropdown" ref={dropdownRef}>
            <button type="button" onClick={toggleDropdown} className="dropbtn">
                {getDisplay()}
            </button>
            {isOpen && (
                <div className="dropdown-content show">
                    {options.map((option) => (
                        <div key={option.value} onClick={() => handleOptionClick(option)} className="drop-down-menu-item">
                            {isMulti && (
                                <input type="checkbox" checked={value.some(item => item.value === option.value)} readOnly />
                            )}
                            <span>{option.label}</span>
                        </div>
                    ))}
                </div>
            )}
        </div>
    );
};

export default DropDownMenu;