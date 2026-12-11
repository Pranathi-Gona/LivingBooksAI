import React, { createContext, useContext, useState, useEffect } from 'react';
import { settingsAPI } from '../services/api';

const ThemeContext = createContext(null);

export const ThemeProvider = ({ children }) => {
  const [theme, setTheme] = useState(() => localStorage.getItem('livingbooks_theme') || 'light');
  const [fontSize, setFontSize] = useState(() => localStorage.getItem('livingbooks_font_size') || 'medium');

  useEffect(() => {
    document.documentElement.setAttribute('data-theme', theme);
    localStorage.setItem('livingbooks_theme', theme);
  }, [theme]);

  useEffect(() => {
    document.documentElement.setAttribute('data-font-size', fontSize);
    localStorage.setItem('livingbooks_font_size', fontSize);
  }, [fontSize]);

  const updatePreferences = async (newTheme, newFontSize) => {
    if (newTheme) setTheme(newTheme);
    if (newFontSize) setFontSize(newFontSize);
    try {
      await settingsAPI.updatePreferences({
        reader_theme: newTheme,
        reader_font_size: newFontSize,
      });
    } catch (err) {
      // Offline fallback
      console.warn('Could not sync theme preferences to server:', err);
    }
  };

  return (
    <ThemeContext.Provider value={{ theme, setTheme, fontSize, setFontSize, updatePreferences }}>
      {children}
    </ThemeContext.Provider>
  );
};

export const useTheme = () => {
  const context = useContext(ThemeContext);
  if (!context) {
    throw new Error('useTheme must be used within a ThemeProvider');
  }
  return context;
};
