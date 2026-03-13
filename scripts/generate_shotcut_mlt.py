import xml.etree.ElementTree as ET
from xml.dom import minidom

def generate_shotcut_mlt(output_path="assets/video/automated_edit.mlt"):
    """
    Shotcut and OpenShot both use the MLT Multimedia Framework under the hood.
    This script programmatically generates an MLT XML project file that stitches 
    together two hypothetical video clips with a crossfade transition. 
    You can open the resulting .mlt file directly in Shotcut.
    """
    # Create the root element
    mlt = ET.Element("mlt")
    
    # Define a profile
    profile = ET.SubElement(mlt, "profile", description="HD 1080p 25 fps", 
                            width="1920", height="1080", progressive="1", 
                            sample_aspect_num="1", sample_aspect_den="1", 
                            display_aspect_num="16", display_aspect_den="9", 
                            frame_rate_num="25", frame_rate_den="1", 
                            colorspace="709")

    # Playlist containing our assets (producers)
    playlist = ET.SubElement(mlt, "playlist", id="playlist0")
    
    clip1 = ET.SubElement(playlist, "entry", producer="clip1_producer", **{"in": "00:00:00.000", "out": "00:00:05.000"})
    clip2 = ET.SubElement(playlist, "entry", producer="clip2_producer", **{"in": "00:00:04.000", "out": "00:00:10.000"})

    # Tractor defines tracks and transitions
    tractor = ET.SubElement(mlt, "tractor", id="tractor0", global_feed="1")
    track1 = ET.SubElement(tractor, "track", producer="playlist0")
    
    # Define a crossfade (luma transition)
    transition = ET.SubElement(tractor, "transition")
    ET.SubElement(transition, "property", name="a_track").text = "0"
    ET.SubElement(transition, "property", name="b_track").text = "1"
    ET.SubElement(transition, "property", name="mlt_service").text = "luma"
    ET.SubElement(transition, "property", name="in").text = "00:00:04.000"
    ET.SubElement(transition, "property", name="out").text = "00:00:05.000"

    # Format the XML string nicely
    xmlstr = minidom.parseString(ET.tostring(mlt)).toprettyxml(indent="  ")
    
    with open(output_path, "w") as f:
        f.write(xmlstr)
    print(f"Shotcut MLT XML project successfully generated: {output_path}")

if __name__ == "__main__":
    generate_shotcut_mlt()
