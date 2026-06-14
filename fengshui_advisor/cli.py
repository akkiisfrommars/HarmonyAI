import argparse
from fengshui_advisor.core import generate_feng_shui_advice

def main():
    parser = argparse.ArgumentParser(description="AI-Powered Algorithmic Feng Shui Advisor.")
    parser.add_argument("room_image", help="Path to the room layout image.")
    parser.add_argument("--focus", choices=['calm', 'productivity', 'general'], default='general', help="Desired atmosphere focus.")
    parser.add_argument("--elements", choices=['wood', 'fire', 'earth', 'metal', 'water', 'none'], default='none', help="Preferred elemental influence.")
    parser.add_argument("--color", default='neutral', help="Preferred color palette.")

    args = parser.parse_args()

    user_prefs = {
        "focus": args.focus,
        "elements": args.elements,
        "color_palette": args.color
    }

    advice = generate_feng_shui_advice(args.room_image, user_prefs)
    print("\n--- Feng Shui Advice ---")
    print(advice)
    print("----------------------")

if __name__ == "__main__":
    main()
