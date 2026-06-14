from fengshui_advisor.utils import analyze_room_layout, get_user_preferences

def generate_feng_shui_advice(room_image_path: str, user_preferences: dict) -> str:
    """Generates Feng Shui advice based on room layout and user preferences."""
    layout_analysis = analyze_room_layout(room_image_path)
    preferences = get_user_preferences(user_preferences)

    advice = []
    advice.append(f"Analyzing room layout: {layout_analysis['description']}")
    advice.append(f"Considering user preferences: {preferences['description']}")

    # Basic Feng Shui principles applied here
    if 'clutter' in layout_analysis and layout_analysis['clutter'] > 0.7:
        advice.append("- Reduce clutter for better energy flow. Organize and declutter key areas.")
    else:
        advice.append("- Good job on maintaining a clear space. Continue to keep pathways open.")

    if 'door_alignment' in layout_analysis and layout_analysis['door_alignment'] == 'blocked':
        advice.append("- Ensure the main entrance is not blocked. Clear any obstructions.")
    else:
        advice.append("- The main entrance appears clear, promoting welcoming energy.")

    if 'window_view' in layout_analysis and layout_analysis['window_view'] == 'poor':
        advice.append("- Improve window views if possible, or use plants and art to enhance the outlook.")
    else:
        advice.append("- Natural light and views are beneficial. Maximize their presence.")

    if preferences.get('focus') == 'calm':
        advice.append("- For a calm atmosphere, consider soft colors and minimal decor.")
    elif preferences.get('focus') == 'productivity':
        advice.append("- To boost productivity, ensure good lighting and an organized workspace.")

    if preferences.get('elements') == 'wood':
        advice.append("- Incorporate elements of wood, such as plants or wooden furniture, to foster growth.")

    return "\n".join(advice)
