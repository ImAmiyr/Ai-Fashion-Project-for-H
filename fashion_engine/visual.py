import html

def outfit_svg(outfit, palette):
    top = palette[outfit["top_color"]]
    bottom = palette[outfit["bottom_color"]]
    top_label = html.escape(outfit["top_color"])
    bottom_label = html.escape(outfit["bottom_color"])
    # Original schematic vector illustration; intentionally not a photo try-on.
    return f"""
    <div style="width:100%;border:1px solid #8885;border-radius:18px;padding:12px;box-sizing:border-box;">
    <svg viewBox="0 0 560 440" width="100%" role="img" aria-label="پیش‌نمایش شماتیک ست لباس">
      <defs>
        <linearGradient id="bg" x1="0" x2="1" y1="0" y2="1">
          <stop offset="0" stop-color="#888" stop-opacity=".10"/>
          <stop offset="1" stop-color="#888" stop-opacity=".02"/>
        </linearGradient>
      </defs>
      <rect x="4" y="4" width="552" height="432" rx="20" fill="url(#bg)" />
      <text x="280" y="38" text-anchor="middle" font-size="18" fill="currentColor">FASHION CONCEPT</text>
      <!-- Top garment -->
      <path d="M170 100 L218 72 L252 92 L280 112 L308 92 L342 72 L390 100
               L420 190 L370 208 L350 170 L350 260 L210 260 L210 170
               L190 208 L140 190 Z"
            fill="{top}" stroke="#777" stroke-width="3" stroke-linejoin="round"/>
      <path d="M252 92 Q280 128 308 92" fill="none" stroke="#777" stroke-width="3"/>
      <path d="M280 112 L280 252" stroke="#777" stroke-width="2" opacity=".55"/>
      <!-- Bottom garment -->
      <path d="M210 265 L350 265 L365 405 L300 405 L280 310 L260 405 L195 405 Z"
            fill="{bottom}" stroke="#777" stroke-width="3" stroke-linejoin="round"/>
      <path d="M280 270 L280 310" stroke="#777" stroke-width="2" opacity=".5"/>
      <path d="M210 278 L350 278" stroke="#777" stroke-width="2" opacity=".5"/>
      <text x="95" y="145" text-anchor="middle" font-size="15" fill="currentColor">بالاتنه</text>
      <text x="95" y="168" text-anchor="middle" font-size="13" fill="currentColor">{top_label}</text>
      <path d="M120 155 L155 155" stroke="currentColor" opacity=".5"/>
      <text x="465" y="330" text-anchor="middle" font-size="15" fill="currentColor">پایین‌تنه</text>
      <text x="465" y="353" text-anchor="middle" font-size="13" fill="currentColor">{bottom_label}</text>
      <path d="M405 340 L430 340" stroke="currentColor" opacity=".5"/>
    </svg>
    </div>
    """
