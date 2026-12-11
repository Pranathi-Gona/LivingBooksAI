import React, { useState, useEffect } from 'react';
import {
  Settings,
  User,
  KeyRound,
  Sliders,
  Sparkles,
  LogOut,
  CheckCircle,
  AlertCircle,
  Eye,
  Type,
  Sun,
  Moon,
  Coffee,
} from 'lucide-react';
import { useAuth } from '../context/AuthContext';
import { useTheme } from '../context/ThemeContext';
import { useToast } from '../context/ToastContext';
import { authAPI, settingsAPI, aiAPI } from '../services/api';
import LoadingSpinner from '../components/common/LoadingSpinner';

export const SettingsPage = () => {
  const { user, updateUser, logout } = useAuth();
  const { theme, setTheme, fontSize, setFontSize, updatePreferences } = useTheme();
  const { showToast } = useToast();

  // Profile Form
  const [fullName, setFullName] = useState(user?.full_name || '');
  const [profileSaving, setProfileSaving] = useState(false);

  // Password Form
  const [oldPassword, setOldPassword] = useState('');
  const [newPassword, setNewPassword] = useState('');
  const [confirmPassword, setConfirmPassword] = useState('');
  const [passwordSaving, setPasswordSaving] = useState(false);
  const [passwordError, setPasswordError] = useState(null);

  // Reading Preferences
  const [dailyGoal, setDailyGoal] = useState(20);
  const [summaryType, setSummaryType] = useState('full');
  const [prefSaving, setPrefSaving] = useState(false);

  // AI Status
  const [aiStatus, setAiStatus] = useState(null);

  useEffect(() => {
    settingsAPI.getPreferences()
      .then((res) => {
        if (res.data.reader_theme) setTheme(res.data.reader_theme);
        if (res.data.reader_font_size) setFontSize(res.data.reader_font_size);
        if (res.data.daily_reading_goal_minutes) setDailyGoal(res.data.daily_reading_goal_minutes);
        if (res.data.preferred_summary_type) setSummaryType(res.data.preferred_summary_type);
      })
      .catch((err) => console.warn('Could not load preferences:', err));

    aiAPI.getStatus()
      .then((res) => setAiStatus(res.data))
      .catch(() => setAiStatus({ configured: false, message: 'AI Status Unavailable' }));
  }, []);

  const handleProfileSubmit = async (e) => {
    e.preventDefault();
    if (!fullName.trim()) return;

    setProfileSaving(true);
    try {
      const res = await authAPI.updateProfile({ full_name: fullName.trim() });
      updateUser(res.data);
      showToast('Profile updated successfully!', 'success');
    } catch (err) {
      showToast('Failed to update profile.', 'error');
    } finally {
      setProfileSaving(false);
    }
  };

  const handlePasswordSubmit = async (e) => {
    e.preventDefault();
    setPasswordError(null);

    if (newPassword !== confirmPassword) {
      setPasswordError('New passwords do not match.');
      return;
    }

    if (newPassword.length < 6) {
      setPasswordError('Password must be at least 6 characters.');
      return;
    }

    setPasswordSaving(true);
    try {
      await authAPI.changePassword({
        old_password: oldPassword,
        new_password: newPassword,
        confirm_new_password: confirmPassword,
      });
      showToast('Password updated successfully!', 'success');
      setOldPassword('');
      setNewPassword('');
      setConfirmPassword('');
    } catch (err) {
      setPasswordError(err.response?.data?.detail || 'Failed to update password.');
    } finally {
      setPasswordSaving(false);
    }
  };

  const handleReadingPrefSave = async (newTheme = theme, newFont = fontSize, newGoal = dailyGoal, newSum = summaryType) => {
    setPrefSaving(true);
    try {
      await settingsAPI.updatePreferences({
        reader_theme: newTheme,
        reader_font_size: newFont,
        daily_reading_goal_minutes: newGoal,
        preferred_summary_type: newSum,
      });
      updatePreferences(newTheme, newFont);
      showToast('Reading preferences saved!', 'success');
    } catch (err) {
      showToast('Failed to save preferences.', 'error');
    } finally {
      setPrefSaving(false);
    }
  };

  return (
    <div style={{ display: 'flex', flexDirection: 'column', gap: '2rem', maxWidth: '800px', margin: '0 auto', width: '100%' }}>
      {/* Title */}
      <div>
        <h1 className="serif-heading" style={{ fontSize: '1.85rem' }}>Account & Reading Settings</h1>
        <p style={{ color: 'var(--text-muted)', fontSize: '0.95rem' }}>
          Manage your reader preferences, security settings, and AI engine status.
        </p>
      </div>

      {/* Reader Experience & Themes */}
      <div className="card">
        <div className="card-header">
          <div style={{ display: 'flex', alignItems: 'center', gap: '0.6rem' }}>
            <Sliders size={20} style={{ color: 'var(--accent)' }} />
            <h3 style={{ fontSize: '1.15rem', fontWeight: 700 }}>Reader Customization</h3>
          </div>
        </div>

        <div style={{ display: 'flex', flexDirection: 'column', gap: '1.5rem' }}>
          {/* Theme Palette */}
          <div>
            <label className="form-label" style={{ marginBottom: '0.5rem', display: 'block' }}>Reader Color Theme</label>
            <div style={{ display: 'grid', gridTemplateColumns: 'repeat(3, 1fr)', gap: '0.75rem' }}>
              {[
                { id: 'light', label: 'Classic Light', icon: Sun, bg: '#ffffff', border: '#e2e8f0', text: '#0f172a' },
                { id: 'sepia', label: 'Warm Sepia', icon: Coffee, bg: '#fbf0d9', border: '#d5c4a1', text: '#5c3d2e' },
                { id: 'dark', label: 'Midnight Dark', icon: Moon, bg: '#0f172a', border: '#334155', text: '#f8fafc' },
              ].map((t) => {
                const Icon = t.icon;
                const isSelected = theme === t.id;
                return (
                  <button
                    key={t.id}
                    type="button"
                    onClick={() => {
                      setTheme(t.id);
                      handleReadingPrefSave(t.id, fontSize, dailyGoal, summaryType);
                    }}
                    style={{
                      padding: '1rem',
                      borderRadius: 'var(--radius-md)',
                      backgroundColor: t.bg,
                      color: t.text,
                      border: `2px solid ${isSelected ? 'var(--accent)' : t.border}`,
                      display: 'flex',
                      flexDirection: 'column',
                      alignItems: 'center',
                      gap: '0.5rem',
                      cursor: 'pointer',
                      transition: 'all 150ms ease',
                    }}
                  >
                    <Icon size={20} />
                    <span style={{ fontSize: '0.85rem', fontWeight: 600 }}>{t.label}</span>
                  </button>
                );
              })}
            </div>
          </div>

          {/* Font Sizing */}
          <div>
            <label className="form-label" style={{ marginBottom: '0.5rem', display: 'block' }}>Typography Font Size</label>
            <div style={{ display: 'flex', gap: '0.75rem' }}>
              {['small', 'medium', 'large'].map((s) => (
                <button
                  key={s}
                  type="button"
                  className={`btn btn-sm ${fontSize === s ? 'btn-primary' : 'btn-secondary'}`}
                  style={{ flex: 1, textTransform: 'capitalize' }}
                  onClick={() => {
                    setFontSize(s);
                    handleReadingPrefSave(theme, s, dailyGoal, summaryType);
                  }}
                >
                  {s}
                </button>
              ))}
            </div>
          </div>

          {/* Daily Goal & Preferred Summary */}
          <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: '1rem' }}>
            <div className="form-group" style={{ marginBottom: 0 }}>
              <label className="form-label">Daily Reading Goal (Minutes)</label>
              <input
                type="number"
                className="input-text"
                min={5}
                max={300}
                value={dailyGoal}
                onChange={(e) => setDailyGoal(parseInt(e.target.value, 10) || 20)}
                onBlur={() => handleReadingPrefSave(theme, fontSize, dailyGoal, summaryType)}
              />
            </div>

            <div className="form-group" style={{ marginBottom: 0 }}>
              <label className="form-label">Default Summary Style</label>
              <select
                className="input-select"
                value={summaryType}
                onChange={(e) => {
                  setSummaryType(e.target.value);
                  handleReadingPrefSave(theme, fontSize, dailyGoal, e.target.value);
                }}
              >
                <option value="full">Complete Book Summary</option>
                <option value="chapter">Chapter Breakdown</option>
                <option value="bullets">Bullet Points & Notes</option>
                <option value="key_takeaways">Actionable Insights</option>
              </select>
            </div>
          </div>
        </div>
      </div>

      {/* Profile Details Card */}
      <div className="card">
        <div className="card-header">
          <div style={{ display: 'flex', alignItems: 'center', gap: '0.6rem' }}>
            <User size={20} style={{ color: 'var(--accent)' }} />
            <h3 style={{ fontSize: '1.15rem', fontWeight: 700 }}>Profile Information</h3>
          </div>
        </div>

        <form onSubmit={handleProfileSubmit}>
          <div className="form-group">
            <label className="form-label">Full Name</label>
            <input
              type="text"
              className="input-text"
              value={fullName}
              onChange={(e) => setFullName(e.target.value)}
              required
            />
          </div>

          <div className="form-group">
            <label className="form-label">Email Address (Read-only)</label>
            <input
              type="email"
              className="input-text"
              value={user?.email || ''}
              disabled
              style={{ backgroundColor: 'var(--bg-app)', color: 'var(--text-muted)' }}
            />
          </div>

          <button type="submit" className="btn btn-primary" disabled={profileSaving}>
            {profileSaving ? 'Saving Profile...' : 'Save Profile Changes'}
          </button>
        </form>
      </div>

      {/* Change Password Card */}
      <div className="card">
        <div className="card-header">
          <div style={{ display: 'flex', alignItems: 'center', gap: '0.6rem' }}>
            <KeyRound size={20} style={{ color: 'var(--accent)' }} />
            <h3 style={{ fontSize: '1.15rem', fontWeight: 700 }}>Change Password</h3>
          </div>
        </div>

        {passwordError && (
          <div
            style={{
              padding: '0.75rem',
              backgroundColor: 'var(--danger-bg)',
              color: 'var(--danger)',
              borderRadius: 'var(--radius-md)',
              fontSize: '0.85rem',
              marginBottom: '1rem',
              display: 'flex',
              alignItems: 'center',
              gap: '0.5rem',
            }}
          >
            <AlertCircle size={16} />
            <span>{passwordError}</span>
          </div>
        )}

        <form onSubmit={handlePasswordSubmit}>
          <div className="form-group">
            <label className="form-label">Current Password</label>
            <input
              type="password"
              className="input-text"
              placeholder="••••••••"
              value={oldPassword}
              onChange={(e) => setOldPassword(e.target.value)}
              required
            />
          </div>

          <div className="form-group">
            <label className="form-label">New Password</label>
            <input
              type="password"
              className="input-text"
              placeholder="Minimum 6 characters"
              value={newPassword}
              onChange={(e) => setNewPassword(e.target.value)}
              required
            />
          </div>

          <div className="form-group">
            <label className="form-label">Confirm New Password</label>
            <input
              type="password"
              className="input-text"
              placeholder="Re-enter new password"
              value={confirmPassword}
              onChange={(e) => setConfirmPassword(e.target.value)}
              required
            />
          </div>

          <button type="submit" className="btn btn-primary" disabled={passwordSaving}>
            {passwordSaving ? 'Updating Password...' : 'Update Password'}
          </button>
        </form>
      </div>

      {/* AI Engine Status Card */}
      <div className="card">
        <div className="card-header">
          <div style={{ display: 'flex', alignItems: 'center', gap: '0.6rem' }}>
            <Sparkles size={20} style={{ color: 'var(--accent)' }} />
            <h3 style={{ fontSize: '1.15rem', fontWeight: 700 }}>AI Integration Status</h3>
          </div>
          <span className={`badge ${aiStatus?.configured ? 'badge-green' : 'badge-amber'}`}>
            {aiStatus?.configured ? 'Active' : 'Offline Mode'}
          </span>
        </div>

        <p style={{ fontSize: '0.875rem', color: 'var(--text-secondary)', lineHeight: 1.6, marginBottom: '0.75rem' }}>
          {aiStatus?.message}
        </p>
        <div style={{ fontSize: '0.8rem', color: 'var(--text-muted)' }}>
          To activate generative LLM summaries, Q&A, and quiz authoring, set <code>GEMINI_API_KEY</code> in <code>backend/.env</code>.
        </div>
      </div>

      {/* Logout Action */}
      <div style={{ display: 'flex', justifyContent: 'flex-end', paddingTop: '1rem' }}>
        <button
          className="btn btn-outline"
          onClick={logout}
          style={{ borderColor: 'var(--danger-border)', color: 'var(--danger)' }}
        >
          <LogOut size={16} />
          <span>Log Out of LivingBooks AI</span>
        </button>
      </div>
    </div>
  );
};

export default SettingsPage;
