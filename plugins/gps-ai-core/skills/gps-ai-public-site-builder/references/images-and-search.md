# Images, share images and search details

Read when adding, replacing or removing an image, or when a page's search title, description or share image needs work.

## Images

1. Images live in `src/static/assets/`. Andrew's photo is `andrew-cooke.jpg` (referenced from `facilitator.photo`). Logos and favicon are GPS-AI's own; never redraw them.
2. **Adding**: Andrew supplies the image (through his folder and the device bridge). Resize to the size shown (no wider than 1600 px; photos as JPEG, graphics as PNG), give it a plain lower-case name, add meaningful alt text in the page (empty alt only for decoration).
3. **Removing** (for example a photo that must no longer appear): delete the file and every reference in pages and `site.json`, run `npm test`, then search the repository and the built `public/` folder for the file name and the person's name to prove it is gone. Andrew's own copies on his computer go to Superseded, never deleted.
4. Images of other people need their permission; Russell's photo is never used on participant-facing pages. When a photo of a person is removed, ask Andrew once whether their name and bio go too.
5. Andrew's approved photo is `andrew-cooke.jpg` in the template; any other photo of him comes from his folder with his say-so.

## Search details

1. Each page's header holds `title` and `description`; both can use placeholders. Keep the title under about 60 characters and the description under about 155.
2. Thank-you and confirmation pages carry `"noindex": true`. Practice copies are never indexed (the build writes the header).
3. `site.liveUrl` must be the real address so links in search results and shares are right; a custom domain is set up by `gps-ai-website-starter`.

## Share image

1. `src/static/assets/share.png` is the image shown when a link is shared (1200 x 630 px). The template's is a plain GPS-AI image.
2. A site-specific share image (event title, date, Andrew) is designed with `gps-ai-html-design-system` tokens or by Andrew in Canva. It carries no date unless the site is short-lived, because the image is not worked out from `site.json`: if a date on it changes, the image is on the project page's Materials list for the ripple.
3. After publishing, check the preview with a link-preview tool or by pasting the link into a LinkedIn draft (not posting it).
