import React, { useState, useCallback } from 'react';
import {
  Container,
  Paper,
  Box,
  Stepper,
  Step,
  StepLabel,
  Button,
  Alert,
  CircularProgress,
} from '@mui/material';
import FileUploadSection from './FileUploadSection';
import VideoSettingsSection from './VideoSettingsSection';
import UploadProgressSection from './UploadProgressSection';

const steps = ['Select Video', 'Add Details', 'Uploading'];

export default function YouTubeUploader() {
  const [activeStep, setActiveStep] = useState(0);
  const [videoFile, setVideoFile] = useState(null);
  const [videoPreview, setVideoPreview] = useState(null);
  const [loading, setLoading] = useState(false);
  const [uploadProgress, setUploadProgress] = useState(0);
  const [uploadStatus, setUploadStatus] = useState('idle'); // idle, uploading, success, error
  const [errorMessage, setErrorMessage] = useState('');
  const [successMessage, setSuccessMessage] = useState('');
  const [videoId, setVideoId] = useState('');

  const [formData, setFormData] = useState({
    title: '',
    description: '',
    tags: [],
    videoType: 'normal', // 'short' or 'normal'
    privacy: 'unlisted', // 'private', 'unlisted', 'public'
  });

  // Handle file selection
  const handleFileSelect = useCallback((file) => {
    if (!file) return;

    // Validate file type
    const validTypes = ['video/mp4', 'video/quicktime', 'video/x-msvideo', 'video/x-matroska'];
    if (!validTypes.includes(file.type)) {
      setErrorMessage('Invalid file type. Please upload an MP4, MOV, AVI, or MKV file.');
      return;
    }

    // For Shorts: validate video duration (should be <60 seconds)
    // This would require actual video processing - showing placeholder
    if (formData.videoType === 'short' && file.size > 500 * 1024 * 1024) {
      setErrorMessage('Shorts should be under 500MB. File is too large.');
      return;
    }

    setVideoFile(file);
    setErrorMessage('');
    setActiveStep(1);

    // Create preview
    const reader = new FileReader();
    reader.onload = (e) => {
      setVideoPreview(e.target.result);
    };
    reader.readAsDataURL(file);
  }, [formData.videoType]);

  // Handle form data changes
  const handleFormChange = (field, value) => {
    setFormData((prev) => ({
      ...prev,
      [field]: value,
    }));
  };

  // Handle tags
  const handleTagAdd = (tag) => {
    if (tag && !formData.tags.includes(tag)) {
      setFormData((prev) => ({
        ...prev,
        tags: [...prev.tags, tag],
      }));
    }
  };

  const handleTagRemove = (tagToRemove) => {
    setFormData((prev) => ({
      ...prev,
      tags: prev.tags.filter((tag) => tag !== tagToRemove),
    }));
  };

  // Handle upload
  const handleUpload = async () => {
    if (!videoFile || !formData.title) {
      setErrorMessage('Please provide a video file and title.');
      return;
    }

    // Warn if Shorts requirements might not be met
    if (formData.videoType === 'short') {
      const confirmed = window.confirm(
        '⚠️ Shorts Requirement Check:\n\n' +
        '• Duration: 15-60 seconds?\n' +
        '• Aspect Ratio: Vertical (9:16)?\n\n' +
        'YouTube will review and reject if requirements not met.\n' +
        'Continue?'
      );
      if (!confirmed) return;
    }

    setActiveStep(2);
    setLoading(true);
    setUploadStatus('uploading');
    setUploadProgress(0);
    setErrorMessage('');
    setSuccessMessage('');

    try {
      // Prepare form data
      const uploadFormData = new FormData();
      uploadFormData.append('video', videoFile);
      uploadFormData.append('title', formData.title);
      uploadFormData.append('description', formData.description);
      uploadFormData.append('tags', JSON.stringify(formData.tags));
      uploadFormData.append('videoType', formData.videoType);
      uploadFormData.append('privacy_status', formData.privacy);
      uploadFormData.append('is_short', formData.videoType === 'short');

      // TODO: Replace with actual YouTube API endpoint
      // This should connect to your Python backend or YouTube Data API
      const response = await simulateUpload(uploadFormData);

      setUploadProgress(100);
      setUploadStatus('success');
      setVideoId(response.video_id);
      setSuccessMessage(`Video uploaded successfully! ID: ${response.video_id}`);

      // Reset form after 3 seconds
      setTimeout(() => {
        resetForm();
      }, 3000);
    } catch (error) {
      setUploadStatus('error');
      setErrorMessage(error.message || 'Upload failed. Please try again.');
    } finally {
      setLoading(false);
    }
  };

  // Simulate upload with progress (replace with real API call)
  const simulateUpload = async (formData) => {
    return new Promise((resolve, reject) => {
      let progress = 0;
      const interval = setInterval(() => {
        progress += Math.random() * 30;
        if (progress >= 100) {
          progress = 100;
          clearInterval(interval);
          // TODO: Replace this with actual API call to your backend
          // Example:
          // const response = await fetch('/api/upload', {
          //   method: 'POST',
          //   body: formData,
          //   onUploadProgress: (e) => {
          //     setUploadProgress((e.loaded / e.total) * 100);
          //   }
          // });
          resolve({
            video_id: 'dQw4w9WgXcQ', // Placeholder - will be replaced with real response
            success: true,
          });
        }
        setUploadProgress(Math.min(progress, 99));
      }, 500);

      // Simulate potential error (10% chance)
      // setTimeout(() => {
      //   if (Math.random() < 0.1) {
      //     clearInterval(interval);
      //     reject(new Error('Upload interrupted. Please try again.'));
      //   }
      // }, 2000);
    });
  };

  // Reset form
  const resetForm = () => {
    setVideoFile(null);
    setVideoPreview(null);
    setFormData({
      title: '',
      description: '',
      tags: [],
      videoType: 'normal',
      privacy: 'unlisted',
    });
    setActiveStep(0);
    setUploadProgress(0);
    setUploadStatus('idle');
    setVideoId('');
  };

  // Handle step back
  const handleBack = () => {
    if (activeStep > 0) {
      setActiveStep(activeStep - 1);
    }
  };

  return (
    <Container maxWidth="md" sx={{ py: 4 }}>
      {/* Header */}
      <Box sx={{ mb: 4, textAlign: 'center' }}>
        <h1 style={{ fontSize: '2.5rem', margin: '0 0 0.5rem 0', color: '#282c34' }}>
          📱 YouTube Uploader
        </h1>
        <p style={{ fontSize: '1.1rem', color: '#666', margin: 0 }}>
          Upload your videos to YouTube with ease
        </p>
      </Box>

      {/* Stepper */}
      <Stepper activeStep={activeStep} sx={{ mb: 4 }}>
        {steps.map((label) => (
          <Step key={label}>
            <StepLabel>{label}</StepLabel>
          </Step>
        ))}
      </Stepper>

      {/* Alerts */}
      {errorMessage && (
        <Alert severity="error" sx={{ mb: 2 }} onClose={() => setErrorMessage('')}>
          {errorMessage}
        </Alert>
      )}

      {successMessage && (
        <Alert severity="success" sx={{ mb: 2 }} onClose={() => setSuccessMessage('')}>
          {successMessage}
        </Alert>
      )}

      {/* Content */}
      <Paper elevation={3} sx={{ p: 4, mb: 3 }}>
        {/* Step 0: File Upload */}
        {activeStep === 0 && (
          <FileUploadSection
            onFileSelect={handleFileSelect}
            videoPreview={videoPreview}
            videoFile={videoFile}
          />
        )}

        {/* Step 1: Video Settings */}
        {activeStep === 1 && (
          <VideoSettingsSection
            formData={formData}
            onFormChange={handleFormChange}
            onTagAdd={handleTagAdd}
            onTagRemove={handleTagRemove}
            videoFile={videoFile}
          />
        )}

        {/* Step 2: Upload Progress */}
        {activeStep === 2 && (
          <UploadProgressSection
            uploadProgress={uploadProgress}
            uploadStatus={uploadStatus}
            videoId={videoId}
          />
        )}
      </Paper>

      {/* Action Buttons */}
      <Box sx={{ display: 'flex', justifyContent: 'space-between', gap: 2 }}>
        <Button
          disabled={activeStep === 0 || loading}
          onClick={handleBack}
          variant="outlined"
          sx={{ px: 4 }}
        >
          Back
        </Button>

        <Box sx={{ display: 'flex', gap: 2 }}>
          {uploadStatus === 'success' && (
            <Button
              onClick={resetForm}
              variant="contained"
              sx={{ px: 4 }}
              color="success"
            >
              Upload Another
            </Button>
          )}

          {activeStep < 2 && uploadStatus !== 'success' && (
            <Button
              onClick={() => (activeStep === 1 ? handleUpload() : setActiveStep(1))}
              variant="contained"
              disabled={loading || (activeStep === 1 && !formData.title)}
              sx={{ px: 4 }}
            >
              {loading ? <CircularProgress size={24} /> : activeStep === 0 ? 'Next' : 'Upload'}
            </Button>
          )}
        </Box>
      </Box>
    </Container>
  );
}
