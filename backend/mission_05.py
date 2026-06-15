# ═══════════════════════════════════════════════════════
# MISSION 05 — Break It & Fix It!
# Branch: mission-05-yourname
# ═══════════════════════════════════════════════════════

# ── Paste your complete simulate_growth() here ───────
# Include all helper functions: will_germinate,
# daily_growth_rate, health_status, simulate_growth
# ─────────────────────────────────────────────────────

def will_germinate(ph):
    """Returns True if pH is between 5.5 and 7.5 inclusive"""
    if not isinstance(ph, (int, float)):
        return False
    return 5.5 <= ph <= 7.5

def daily_growth_rate(ph, day):
    """Returns growth rate based on pH and day number"""
    if not isinstance(ph, (int, float)) or ph < 0 or ph > 14:
        return 0
    
    if ph < 5.5:
        rate = 0.3  # too acidic
    elif ph > 7.5:
        rate = 0.2  # too alkaline
    else:
        # Optimal growth for pH 6.5
        rate = 1.0 - abs(ph - 6.5) * 0.2
    
    # Growth slows down after day 5
    if day > 5:
        rate *= 0.7
    
    return max(0, rate)

def health_status(ph):
    """Returns health description based on pH"""
    if not isinstance(ph, (int, float)) or ph < 0 or ph > 14:
        return "Invalid pH"
    elif ph < 4 or ph > 10:
        return "Dead ❌"
    elif ph < 5.5:
        return "Struggling ⚠️"
    elif ph > 7.5:
        return "Weak ⚠️"
    else:
        return "Healthy ✅"

def simulate_growth(ph, days=7):
    """
    Simulates plant growth over specified days.
    Returns dictionary with daily heights and final status.
    """
    # Input validation
    if not isinstance(ph, (int, float)):
        ph = 6.5  # default if invalid type
    if ph < 0 or ph > 14:
        ph = max(0, min(14, ph))  # clamp to valid range
    
    if not will_germinate(ph):
        return {"error": "Plant will not germinate", "heights": [0] * days}
    
    heights = []
    current_height = 0
    
    for day in range(1, days + 1):
        rate = daily_growth_rate(ph, day)
        current_height += rate
        heights.append(round(current_height, 2))
    
    return {
        "heights": heights,
        "status": health_status(ph),
        "final_height": heights[-1] if heights else 0
    }


# ───────────────────────────────────────────────────────
# TODO 1: Run all test cases without crashing
# ───────────────────────────────────────────────────────

test_cases = [0, 14, 6.5, -1, 100]

print("🧪 RUNNING ALL TEST CASES")
print("=" * 50)

for ph in test_cases:
    print(f"\nTesting pH = {ph}...")
    try:
        result = simulate_growth(ph)
        print(f"  ✅ HANDLES OK")
        if "error" in result:
            print(f"     Message: {result['error']}")
        else:
            print(f"     Status: {result['status']}, Final height: {result['final_height']:.2f}cm")
    except Exception as e:
        print(f"  ❌ CRASHED: {e}")


# ───────────────────────────────────────────────────────
# TODO 2: Write a safe_input() function
# ───────────────────────────────────────────────────────

def safe_input():
    """Continuously prompts user for valid pH between 0-14"""
    while True:
        try:
            user_input = input("Enter pH (0–14): ")
            ph = float(user_input)
            if 0 <= ph <= 14:
                return ph
            else:
                print("⚠️  pH must be between 0 and 14. Try again.")
        except ValueError:
            print("⚠️  Please enter a number, not a word!")
        except KeyboardInterrupt:
            print("\n👋 Goodbye!")
            return 6.5  # default on exit


# ───────────────────────────────────────────────────────
# TODO 3: Compare your simulation to your real experiment
# ───────────────────────────────────────────────────────

# Fill in your actual measurements from science class ↓
real_data = {
    "day_1": 0.5,   # replace with your real cm value
    "day_2": 1.2,
    "day_3": 2.1,
    "day_4": 3.0,
    "day_5": 4.2,
    "day_6": 5.1,
    "day_7": 6.0,
}

# The pH you actually used in your experiment:
real_ph = 6.5   # ← change this to your actual pH

print("\n📊 REAL vs SIMULATED COMPARISON")
print(f"Experiment pH: {real_ph}")
print("=" * 55)
print(f"{'Day':<5} | {'Real (cm)':<12} | {'Simulated (cm)':<16} | Close?")
print("-" * 55)

# YOUR COMPARISON LOOP HERE ↓
simulation = simulate_growth(real_ph, days=7)

for day in range(1, 8):
    day_key = f"day_{day}"
    real_height = real_data.get(day_key, 0)
    simulated_height = simulation["heights"][day-1] if day <= len(simulation["heights"]) else 0
    
    difference = abs(real_height - simulated_height)
    is_close = "✅ Yes" if difference < 0.5 else "⚠️  No"
    
    print(f"{day:<5} | {real_height:<12.2f} | {simulated_height:<16.2f} | {is_close}")

# Additional analysis
print("\n" + "=" * 55)
print("📈 ANALYSIS")
print("-" * 55)
print(f"Simulation status at pH {real_ph}: {simulation['status']}")
print(f"Final real height: {real_data['day_7']:.2f}cm")
print(f"Final simulated height: {simulation['final_height']:.2f}cm")
print(f"Difference: {abs(real_data['day_7'] - simulation['final_height']):.2f}cm")

if abs(real_data['day_7'] - simulation['final_height']) < 1.0:
    print("✅ EXCELLENT! Your simulation closely matches real data!")
elif abs(real_data['day_7'] - simulation['final_height']) < 2.0:
    print("👍 GOOD! The model captures the general growth pattern.")
else:
    print("🤔 INTERESTING! Why might reality differ from the model?")
    print("   Possible factors: temperature, light, soil nutrients, measurement error")


# ════════════════════════════════════════════════════
# 🧪 MISSION 05 — CHECK YOUR WORK
# ════════════════════════════════════════════════════

print("\n" + "─" * 45)
print("🧪 CHECKING YOUR WORK...")
print("─" * 45)

passed = 0
total = 0

def check(label, got, expected):
    global passed, total
    total += 1
    if got == expected:
        print(f"  ✅  {label}")
        passed += 1
    else:
        print(f"  ❌  {label}")
        print(f"       expected: '{expected}'  |  got: '{got}'")

# ── Test 1: safe_input exists and is callable ─────────
print("\n📌 Testing safe_input() exists:")
total += 1
if callable(globals().get("safe_input")):
    print("  ✅  safe_input() function exists")
    passed += 1
else:
    print("  ❌  safe_input() function not found — did you define it?")

# ── Test 2: simulate_growth doesn't crash on edge cases
print("\n📌 Testing edge cases don't crash:")
edge_cases = [0, 14, -1, 100]
for val in edge_cases:
    total += 1
    try:
        simulate_growth(val)
        print(f"  ✅  simulate_growth({val}) — handled without crashing")
        passed += 1
    except Exception as e:
        print(f"  ❌  simulate_growth({val}) crashed: {e}")

# ── Test 3: real_data has been filled in ──────────────
print("\n📌 Checking real_data:")
total += 1
filled = [v for v in real_data.values() if v is not None]
if len(filled) == 7:
    print(f"  ✅  All 7 days of real data filled in!")
    passed += 1
elif len(filled) > 0:
    print(f"  ⚠️   {len(filled)}/7 days filled in — add the rest from your notebook")
    passed += 1  # partial credit
else:
    print(f"  ❌  real_data is all None — fill in your actual measurements!")

# ── Final score ───────────────────────────────────────
print("\n" + "─" * 45)
if passed == total:
    print(f"  🏆 {passed}/{total} passed — Mission 05 Complete!")
    print("  You finished the whole project! This is real software. 🎉")
    print("\n  git add .")
    print("  git commit -m \"Mission 05: testing and bug fixes complete\"")
    print("  git push origin mission-05-yourname")
elif passed >= total // 2:
    print(f"  🔥 {passed}/{total} passed — So close! Check the ❌ above.")
else:
    print(f"  💪 {passed}/{total} passed — Keep going!")
    print("  Tip: make sure safe_input() is defined and real_data is filled in.")
print("─" * 45)