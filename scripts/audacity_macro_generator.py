def generate_audacity_macro(output_path="assets/audio/AI_Mastering_Macro.txt"):
    """
    Programmatically generates an Audacity Macro (a text file).
    Audacity allows users to apply a chain of effects automatically.
    This simulates an automated "AI Mastering" pipeline using standard Audacity / Ardour plugins.
    """
    macro_commands = [
        "SelectAll:",
        "Normalize:ApplyGain='1' PeakLevel='-1' RemoveDcOffset='1' StereoIndependent='0'",
        "Compressor:AttackTime='0.1' NoiseFloor='-40' Normalize='1' Ratio='2.5' ReleaseTime='1' Threshold='-15' UsePeak='0'",
        "GraphicEq:EqName='unnamed' FilterLength='8191' InterpolateLin='0' InterpolationMethod='B-spline' \\"
        "f0='20' f1='25' f2='31.5' f3='40' f4='50' f5='63' f6='80' f7='100' f8='125' \\"
        "f9='160' f10='200' f11='250' f12='315' f13='400' f14='500' f15='630' f16='800' f17='1000' \\"
        "v0='0' v1='0' v2='0' v3='0' v4='0' v5='0' v6='0' v7='0' v8='0' v9='0' v10='0' v11='0' \\"
        "v12='0' v13='0' v14='0' v15='0' v16='0' v17='1.5'", # Slight high-mid boost
        "Limiter:gain-L='0' gain-R='0' hold='10' limit='-0.5' makeup='No' thresh='-3' type='HardLimit'",
        "ExportMp3:"
    ]
    
    with open(output_path, "w") as f:
        for command in macro_commands:
            f.write(f"{command}\\n")
            
    print(f"Audacity Automating Macro successfully generated: {output_path}")

if __name__ == "__main__":
    generate_audacity_macro()
