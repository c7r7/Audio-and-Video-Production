import xml.etree.ElementTree as ET
from xml.dom import minidom

def generate_lmms_project(output_path="assets/audio/AI_Generated_Beat.mmp"):
    """
    Programmatically generates an LMMS project file (.mmp is XML-based).
    This creates a basic sequencer track with a few notes.
    """
    lmms = ET.Element("lmms-project", version="1.2.2")
    
    # Head element for tempo, signature
    head = ET.SubElement(lmms, "head", timesig_numerator="4", timesig_denominator="4", 
                         mastervol="100", masterpitch="0", bpm="120")
    
    # Song element
    song = ET.SubElement(lmms, "song")
    
    # Track container
    trackcontainer = ET.SubElement(song, "trackcontainer", type="song")
    
    # Create an instrument track
    track = ET.SubElement(trackcontainer, "track", name="AI Synth", type="instrumenttrack")
    
    # Add an instrument (e.g. TripleOscillator, standard in LMMS)
    instrument = ET.SubElement(track, "instrument", name="tripleoscillator")
    
    # Create the pattern (piano roll block)
    pattern = ET.SubElement(track, "pattern", pos="0", steps="16", muted="0")
    
    # Add notes to the pattern
    # The 'pos' is in LMMS internal ticks (usually 192 per beat)
    ET.SubElement(pattern, "note", pos="0", key="45", len="192", vol="100", pan="0")
    ET.SubElement(pattern, "note", pos="384", key="48", len="192", vol="100", pan="0")
    ET.SubElement(pattern, "note", pos="768", key="52", len="384", vol="100", pan="0")
    
    # Format the XML string and save
    xmlstr = minidom.parseString(ET.tostring(lmms)).toprettyxml(indent="  ")
    
    with open(output_path, "w") as f:
        f.write(xmlstr)
        
    print(f"LMMS XML project successfully generated: {output_path}")

if __name__ == "__main__":
    generate_lmms_project()
