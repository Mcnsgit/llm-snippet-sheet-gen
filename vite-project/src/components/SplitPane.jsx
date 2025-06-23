import React from 'react';
import './styles/SplitPane.css';

const SplitPane = ({ children, leftWidth = 1, rightWidth = 1 }) => {
  const [left, right] = React.Children.toArray(children);

  return (
    <div className="split-pane-container">
      <div className="split-pane-panel" style={{ flex: leftWidth }}>
        {left}
      </div>
      <div className="split-pane-panel" style={{ flex: rightWidth }}>
        {right}
      </div>
    </div>
  );
};

export default SplitPane;

