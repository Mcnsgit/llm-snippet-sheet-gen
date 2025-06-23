import React, { useState, useEffect, useRef } from 'react';
import './styles/DropDownMenu.css';

function DropDownMenu({ title, items, onSelect, isMulti, value }) {
    const [isOpen, setIsOpen] = useState(false);
    const dropdownRef = useRef(null);

    const toggleDropdown = () => setIsOpen(!isOpen);

    useEffect(() => {
        const handleClickOutside = (event) => {
            if (dropdownRef.current && !dropdownRef.current.contains(event.target)) {
                setIsOpen(false);
            }
        };
        document.addEventListener("mousedown", handleClickOutside);
        return () => {
            document.removeEventListener("mousedown", handleClickOutside);
        };
    }, []);

    const handleSelect = (item) => {
        if (item.type === 'separator') return;

        if (!isMulti) {
            onSelect(item);
            setIsOpen(false);
        } else {
            const currentValue = value || [];
            const isSelected = currentValue.some(v => v.value === item.value);
            const newSelection = isSelected
                ? currentValue.filter(v => v.value !== item.value)
                : [...currentValue, item];
            onSelect(newSelection);
        }
    };

    const getDisplay = () => {
        if (isMulti) {
            if (!value || value.length === 0) return title;
            if (value.length === 1) return value[0].label;
            return `${value.length} selected`;
        }
        return title;
    };

    return (
        <div className="dropdown" ref={dropdownRef}>
            <button onClick={toggleDropdown} className="dropbtn">{getDisplay()}</button>
            <div id="myDropdown" className={`dropdown-content ${isOpen ? 'show' : ''}`}>
                {items.map((item, index) => {
                    if (item.type === 'separator') {
                        return <div key={index} className="separator"></div>;
                    }
                    
                    const isSelected = isMulti && Array.isArray(value) && value.some(v => v.value === item.value);

                    return (
                        <div key={index} onClick={() => handleSelect(item)} className={`dropdown-item ${item.className || ''} ${isSelected ? 'selected' : ''}`}>
                            {isMulti && (
                                <input type="checkbox" checked={isSelected} readOnly className="dropdown-checkbox" />
                            )}
                            {item.icon && <span className="icon" dangerouslySetInnerHTML={{ __html: item.icon }} />}
                            <span className="item-label">{item.label}</span>
                        </div>
                    );
                })}
            </div>
        </div>
    );
}

export default DropDownMenu;