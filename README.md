# SIR Help Desk System — Shali Banda Voter Database

**Fast, responsive voter search and filter application for Shali Banda Division**

## Features

✅ **Instant Search** - Search by voter name or door number  
✅ **Smart Filters** - Filter by area (18-4/18-5), gender, age group, police station  
✅ **Mobile Optimized** - Perfect on desktop, tablet, and mobile phones  
✅ **Offline Ready** - Works offline with service worker caching  
✅ **Progressive Web App** - Install as app on any device  
✅ **Intro Video** - Auto-plays with skip option  
✅ **Zero Dependencies** - Pure HTML/CSS/JS, no build required  
✅ **Fast Loading** - Loads 12,000+ voter records instantly  
✅ **Accessible** - WCAG compliant with proper ARIA labels  

## Project Structure

```
ShalibandaBJP/
├── index.html              # Main web app
├── voter_data.json         # Voter database (12,007 records)
├── bjp_logo.jpg            # Header logo
├── intro_app.mp4           # Intro video
├── manifest.json           # PWA manifest
├── sw.js                   # Service worker
├── netlify.toml            # Netlify deployment config
├── extract_data.py         # Data extraction script
├── voter_database.xlsx     # Original Excel source
├── .gitignore              # Git ignore rules
└── README.md               # This file
```

## Data Structure

Each voter record contains:
```
[PS, SL, House No, Name, Relation Abbr, Relation Name, Gender, Age, EPIC, Area]
```

Example:
```json
[52, 2, "18-4-16", "Maruthi", "F", "Vittal", "M", 25, "", "18-4 (Shalibanda)"]
```

## Quick Start (Local)

1. **Download/Clone the repository**
   ```bash
   git clone <repo-url>
   cd ShalibandaBJP
   ```

2. **Serve locally** (Python 3)
   ```bash
   python -m http.server 8000
   # Open http://localhost:8000
   ```

   Or (Python 2)
   ```bash
   python -m SimpleHTTPServer 8000
   ```

3. **Serve with Node.js**
   ```bash
   npx http-server
   ```

## Deployment on Netlify

### Method 1: GitHub + Netlify (Recommended)

1. **Create GitHub Repository**
   ```bash
   git init
   git add .
   git commit -m "Initial commit - SIR Help Desk v2.0.1"
   git branch -M main
   git remote add origin https://github.com/USERNAME/ShalibandaBJP.git
   git push -u origin main
   ```

2. **Connect to Netlify**
   - Go to [netlify.com](https://netlify.com)
   - Click "Add new site" → "Import an existing project"
   - Select GitHub and authorize
   - Choose your repository
   - Build settings (auto-filled):
     - **Build command:** (leave empty)
     - **Publish directory:** `.`
   - Click "Deploy site"

3. **Custom Domain** (Optional)
   - In Netlify dashboard, go to Domain settings
   - Add your custom domain and configure DNS

### Method 2: Direct Drag-and-Drop

1. Download all files from your folder
2. Go to [netlify.com/drop](https://app.netlify.com/drop)
3. Drag and drop the entire folder
4. Your site goes live instantly!

### Method 3: Netlify CLI

```bash
# Install Netlify CLI
npm install -g netlify-cli

# Deploy from folder
netlify deploy --prod --dir=.

# Site goes live at auto-generated URL
```

## Features Explained

### Search & Filter
- **Name Search**: Type partial name (e.g., "Ravi")
- **Door Number**: Enter house number (e.g., "18-4-37")
- **Area Filter**: 18-4 or 18-5 division
- **Gender Filter**: Male or Female
- **Age Groups**: 18-25, 26-40, 41-60, 61+
- **Police Station**: All PS or specific PS

### Mobile View
- Responsive design adapts to all screen sizes
- Relation names are horizontally scrollable if too long
- Touch-friendly buttons and inputs
- Bottom navigation sticky search
- Full name always visible

### Intro Video
- Auto-plays on page load
- Skip button in bottom-right corner
- Auto-skips after 5 seconds or if video fails to load
- Scroll support for oversized videos

### Offline Support
- Service worker caches all assets
- Works offline after first visit
- Automatic cache updates on new version

### Progressive Web App
- Install as app on home screen (iOS/Android)
- Works like native app
- Custom shortcuts and icons

## Data Maintenance

### Update Voter Data

1. **Replace Excel file**
   ```bash
   # Place updated voter_database.xlsx in folder
   ```

2. **Re-extract data**
   ```bash
   python extract_data.py
   ```

3. **Verify output**
   ```bash
   # Check voter_data.json was created
   # Sample check: wc -l voter_data.json
   ```

4. **Commit and push**
   ```bash
   git add voter_data.json
   git commit -m "Update voter database - $(date +%Y-%m-%d)"
   git push
   ```

Netlify auto-deploys on push!

## Performance

- **Load Time**: < 2 seconds (fully cached)
- **Database Size**: ~2.5 MB (voter_data.json)
- **First Load**: 15-30 seconds
- **Subsequent Loads**: Instant (cached)
- **Search Time**: < 100ms for 12,000 records

## Browser Support

✅ Chrome/Edge 80+  
✅ Firefox 75+  
✅ Safari 13+  
✅ Mobile Safari (iOS 13+)  
✅ Mobile Chrome/Firefox  

## Accessibility

- WCAG 2.1 Level AA compliant
- Keyboard navigation support
- Screen reader friendly
- Color contrast ratios met
- Resize text support

## Security

- No external API calls
- No backend server
- Data served locally
- HTTPS enforced on Netlify
- Content Security Policy headers
- No tracking or analytics

## Troubleshooting

### Voter data not loading
- Check if `voter_data.json` exists in same directory
- Check browser console (F12) for errors
- Try refreshing (Ctrl+Shift+R - hard refresh)
- Clear browser cache

### Intro video not playing
- Check if `intro_app.mp4` exists
- Video should skip after 5 seconds
- Update video file with MP4 format

### Search not working
- Ensure all filters are cleared
- Check Name/Door Number spelling
- Verify voter exists in database

### PWA not installing
- Use HTTPS (auto on Netlify)
- Manifest.json must be valid JSON
- Try on Chrome/Android first

## Version History

### v2.0.1 (Current)
- Full relation names display
- Scrollable relation names on mobile
- Improved video handling
- Better error messages
- Service worker support
- PWA manifest
- Netlify config

### v2.0.0
- Production ready version
- Mobile optimizations
- Multiple filter support

### v1.0.0
- Initial release
- Basic search functionality

## Contributing

1. Fork repository
2. Create feature branch (`git checkout -b feature/improvement`)
3. Commit changes (`git commit -am 'Add improvement'`)
4. Push to branch (`git push origin feature/improvement`)
5. Submit Pull Request

## License

Public Data - Open Source  
For political campaign use

## Contact

**Yeerakar Naresh**  
BJP Contested MLA  
Shali Banda Division  

## Support

For issues or questions:
- Check README troubleshooting
- Review browser console (F12)
- Verify data file exists
- Try hard refresh (Ctrl+Shift+R)

---

**Ready to Deploy?** → [Deploy to Netlify Now](https://app.netlify.com/start)

**Status**: ✅ Production Ready | 📱 Mobile Optimized | 🚀 Zero Config Deploy
