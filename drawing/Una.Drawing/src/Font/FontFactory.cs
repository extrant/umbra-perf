using System.Linq;

namespace Una.Drawing.Font;

internal static class FontFactory
{
    internal static IFont CreateFromFontFamily(
        string fontFamily,
        float sizeOffset = 0
    )
    {
        SKFontStyleSet styles    = SKFontManager.Default.GetFontStyles(fontFamily);
        SKFontStyle    fontStyle = styles.FirstOrDefault(
                style => style.Weight >= 400
                    && style.Slant == SKFontStyleSlant.Upright
                )
            ?? (styles.FirstOrDefault() ?? new());

        SKTypeface  srcTypeface = SKTypeface.FromFamilyName(fontFamily, fontStyle);

        return new DynamicFont(srcTypeface, FontRegistry.Glyphs, sizeOffset);
    }

    internal static IFont CreateFromFontFile(FileInfo file, float sizeOffset)
    {
        return new DynamicFont(LoadTypeface(file), FontRegistry.Glyphs, sizeOffset);
    }

    /// <summary>
    /// Loads the typeface from a font file. For a font collection (.ttc or
    /// .otc) the Simplified Chinese face is used when there is one, since the
    /// first face of the CJK collections that Dalamud ships is the Japanese
    /// one, which draws many Chinese characters with Japanese glyph forms.
    /// </summary>
    private static SKTypeface LoadTypeface(FileInfo file)
    {
        string extension = file.Extension.ToLowerInvariant();
        if (extension is not (".ttc" or ".otc")) return SKTypeface.FromFile(file.FullName);

        SKTypeface? first = null;

        for (var index = 0; index < MaxCollectionFaces; index++) {
            SKTypeface? face = SKTypeface.FromFile(file.FullName, index);
            if (face is null) break;

            if (face.FamilyName.EndsWith(" SC", StringComparison.OrdinalIgnoreCase)) {
                first?.Dispose();
                return face;
            }

            if (first is null) {
                first = face;
            } else {
                face.Dispose();
            }
        }

        return first ?? SKTypeface.FromFile(file.FullName);
    }

    private const int MaxCollectionFaces = 32;

    internal static IFont CreateFromFontStream(Stream stream, float sizeOffset)
    {
        return new DynamicFont(SKTypeface.FromStream(stream), FontRegistry.Glyphs, sizeOffset);
    }
}
