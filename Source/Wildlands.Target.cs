using UnrealBuildTool;

public class WildlandsTarget : TargetRules
{
    public WildlandsTarget(TargetInfo Target) : base(Target)
    {
        Type = TargetType.Game;
        DefaultBuildSettings = BuildSettingsVersion.V5;
        IncludeOrderVersion = EngineIncludeOrderVersion.Unreal5_8;
        ExtraModuleNames.Add("Wildlands");
    }
}
