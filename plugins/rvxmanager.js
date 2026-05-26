const { cmd } = require('../lib');
const axios = require('axios');

cmd({
  pattern: 'rvxmanager',
  alias: ['rvx', 'rvxm'],
  desc: 'Get latest RVX-Manager release from GitHub',
  category: 'tools',
  filename: __filename
}, async (conn, mek, m, { from, reply }) => {
  try {
    const { data } = await axios.get(
      'https://api.github.com/repos/inotia00/RVX-Manager/releases/latest',
      {
        headers: {
          'User-Agent': 'FrediMD-Bot',
          'Accept': 'application/vnd.github.v3+json'
        }
      }
    );

    const version = data.tag_name || 'Unknown';
    const releaseName = data.name || version;
    const publishedAt = data.published_at
      ? new Date(data.published_at).toDateString()
      : 'Unknown';
    const releaseUrl = data.html_url || '';

    const apkAssets = (data.assets || []).filter(a => a.name.endsWith('.apk'));
    let downloadLinks = '';
    for (const asset of apkAssets) {
      const sizeMB = (asset.size / (1024 * 1024)).toFixed(2);
      downloadLinks += `\n📥 *${asset.name}* (${sizeMB} MB)\n${asset.browser_download_url}\n`;
    }
    if (!downloadLinks) downloadLinks = '\n_No APK assets found in this release._\n';

    const msg = `╔══════════════════════╗
║    *RVX-MANAGER*     ║
╚══════════════════════╝

📦 *Version:* ${version}
📝 *Release:* ${releaseName}
📅 *Date:* ${publishedAt}
🔗 *GitHub:* ${releaseUrl}

━━━━━━━━ *Downloads* ━━━━━━━━
${downloadLinks}
━━━━━━━━━━━━━━━━━━━━━━━━
_Source: inotia00/RVX-Manager_`;

    await reply(msg);
  } catch (e) {
    await reply(`❌ Failed to fetch RVX-Manager release.\n_Error: ${e.message}_`);
  }
});
