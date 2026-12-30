extends Control

const TITLE := "WILDLANDS"
const SUBTITLE := "THE UNTAMED WORLD"

func _ready() -> void:
	var background := ColorRect.new()
	background.color = Color(0.035, 0.055, 0.045, 1.0)
	background.set_anchors_and_offsets_preset(Control.PRESET_FULL_RECT)
	add_child(background)
	var center := CenterContainer.new()
	center.set_anchors_and_offsets_preset(Control.PRESET_FULL_RECT)
	add_child(center)
	var stack := VBoxContainer.new()
	stack.alignment = BoxContainer.ALIGNMENT_CENTER
	stack.add_theme_constant_override("separation", 14)
	center.add_child(stack)
	var title := Label.new()
	title.text = TITLE
	title.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	title.add_theme_font_size_override("font_size", 48)
	title.add_theme_color_override("font_color", Color(0.88, 0.78, 0.53))
	stack.add_child(title)
	var subtitle := Label.new()
	subtitle.text = SUBTITLE
	subtitle.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	subtitle.add_theme_font_size_override("font_size", 18)
	subtitle.add_theme_color_override("font_color", Color(0.78, 0.82, 0.73))
	stack.add_child(subtitle)
	var status := Label.new()
	status.text = "GODOT 4.8 | ANDROID-FIRST | OFFLINE WORLD"
	status.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	status.add_theme_font_size_override("font_size", 12)
	status.add_theme_color_override("font_color", Color(0.55, 0.64, 0.54))
	stack.add_child(status)
