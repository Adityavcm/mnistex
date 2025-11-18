# How to Upload to GitHub

Follow these steps to push your changes to GitHub:

## 1. Check Current Status
```bash
git status
```

## 2. Add All New Files
```bash
git add app.py templates/ static/ requirements.txt run.sh README.md
```

## 3. Commit Changes
```bash
git commit -m "Add web interface for MNIST prediction

- Added Flask backend (app.py) with support for image and .hex files
- Created modern web UI with dark mode styling
- Updated README with web interface documentation
- Added run.sh helper script for easy startup
- Supports both standard image formats and .hex format"
```

## 4. Push to GitHub
```bash
git push origin main
```

If your default branch is `master` instead of `main`, use:
```bash
git push origin master
```

## 5. Verify Upload
Visit your repository at: https://github.com/Adityavcm/fpga-mnist

---

## Troubleshooting

### If you get authentication errors:
You may need to set up a Personal Access Token (PAT) for GitHub:
1. Go to GitHub Settings → Developer settings → Personal access tokens
2. Generate a new token with `repo` permissions
3. Use the token as your password when pushing

### If you need to configure git:
```bash
git config --global user.name "Your Name"
git config --global user.email "your.email@example.com"
```

### To see what will be pushed:
```bash
git diff origin/main
```
or
```bash
git diff origin/master
```
