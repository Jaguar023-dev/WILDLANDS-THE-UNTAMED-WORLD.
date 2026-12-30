using UnrealBuildTool;

public class WildlandsEditorTarget : TargetRules
{
    public WildlandsEditorTarget(TargetInfo Target) : base(Target)
    {
        Type = TargetType.Editor;
        DefaultBuildSettings = BuildSettingsVersion.V5;
        IncludeOrderVersion = EngineIncludeOrderVersion.Unreal5_8;
        ExtraModuleNames.Add("Wildlands");
    }
}
