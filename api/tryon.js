module.exports = async function handler(req, res) {
  if (req.method !== 'POST') {
    res.setHeader('Allow', 'POST');
    return res.status(405).json({ success: false, error: 'Method not allowed' });
  }
  const apiKey = process.env.WEARO_API_KEY;
  if (!apiKey) return res.status(500).json({ success: false, error: 'Wearo API key is not configured on the server.' });
  try {
    const body = req.body || {};
    const userPhoto = body.userPhoto;
    const productImage = body.productImage;
    if (typeof userPhoto !== 'string' || typeof productImage !== 'string' ||
        !userPhoto.startsWith('data:image/') || !productImage.startsWith('data:image/')) {
      return res.status(400).json({ success: false, error: 'Please upload a photo and select a shirt.' });
    }
    if (userPhoto.length > 3000000 || productImage.length > 3000000) {
      return res.status(413).json({ success: false, error: 'Image is too large. Please use a smaller photo.' });
    }
    const upstream = await fetch('https://api.wearo.io/functions/v1/tryon-api', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json', 'X-API-Key': apiKey },
      body: JSON.stringify({ userPhoto, productImage, clothingType: body.clothingType || 'T-shirt', parentUrl: 'https://the-rail-beryl.vercel.app' })
    });
    const data = await upstream.json().catch(() => ({}));
    if (!upstream.ok) {
      const message = data.error || data.message || data.details || 'Wearo could not generate this try-on.';
      return res.status(upstream.status).json({ success: false, error: message });
    }
    return res.status(200).json(data);
  } catch (error) {
    return res.status(500).json({ success: false, error: 'Could not reach the try-on service. Please try again.' });
  }
};
module.exports.config = { maxDuration: 300 };
