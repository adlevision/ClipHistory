
import codecs

from .typings import AddonInfo, BrailleTables, SymbolDictionaries
from .utils import format_nested_section



def generateManifest(
		source: str,
		dest: str,
		addon_info: AddonInfo,
		brailleTables: BrailleTables,
		symbolDictionaries: SymbolDictionaries,
	):
	# Prepare the root manifest section
	with codecs.open(source, "r", "utf-8") as f:
		manifest_template = f.read()
	manifest = manifest_template.format(**addon_info)
	# Add additional manifest sections such as custom braile tables
	# Custom braille translation tables
	if brailleTables:
		manifest += format_nested_section("brailleTables", brailleTables)

	# Custom speech symbol dictionaries
	if symbolDictionaries:
		manifest += format_nested_section("symbolDictionaries", symbolDictionaries)

	with codecs.open(dest, "w", "utf-8") as f:
		f.write(manifest)
