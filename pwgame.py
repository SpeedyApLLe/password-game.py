
import random
import os
import time
import sys


RED     = "\033[91m"
GREEN   = "\033[92m"
YELLOW  = "\033[93m"
CYAN    = "\033[96m"
WHITE   = "\033[97m"
GREY    = "\033[90m"
BOLD    = "\033[1m"
DIM     = "\033[2m"
RESET   = "\033[0m"
BG_GREEN  = "\033[42m\033[30m"
BG_YELLOW = "\033[43m\033[30m"
BG_RED    = "\033[41m\033[97m"
BG_GREY   = "\033[100m\033[97m"

DIFFICULTIES = {
    "1": {"name": "Easy",                    "digits": 3,  "attempts": 6},
    "2": {"name": "Normal",                  "digits": 4,  "attempts": 6},
    "3": {"name": "Hard",                    "digits": 5,  "attempts": 6},
    "4": {"name": "Extreme",                 "digits": 6,  "attempts": 6},
    "5": {"name": "Impossible",              "digits": 7,  "attempts": 5},
    "6": {"name": "Hollow",                  "digits": 9,  "attempts": 5},
    "7": {"name": "color 2 dir/s mr. robot", "digits": 15, "attempts": 2},
}

def clear():
    os.system("cls" if os.name == "nt" else "clear")

def slow_print(text, delay=0.03, end="\n"):
    for ch in text:
        sys.stdout.write(ch)
        sys.stdout.flush()
        time.sleep(delay)
    sys.stdout.write(end)
    sys.stdout.flush()

def glitch_print(text, color=CYAN):
    """Print text with a brief glitch effect."""
    glitch_chars = "@#$%&?!"
    result = []
    for ch in text:
        if ch != " " and random.random() < 0.3:
            result.append(random.choice(glitch_chars))
        else:
            result.append(ch)
    sys.stdout.write(color + "".join(result) + RESET)
    sys.stdout.flush()
    time.sleep(0.08)
    sys.stdout.write("\r" + color + text + RESET + "\n")
    sys.stdout.flush()

def draw_banner():
    banner = f"""
{CYAN}{BOLD}
 ██╗  ██╗ █████╗  ██████╗██╗  ██╗███████╗██████╗ 
 ██║  ██║██╔══██╗██╔════╝██║ ██╔╝██╔════╝██╔══██╗
 ███████║███████║██║     █████╔╝ █████╗  ██████╔╝
 ██╔══██║██╔══██║██║     ██╔═██╗ ██╔══╝  ██╔══██╗
 ██║  ██║██║  ██║╚██████╗██║  ██╗███████╗██║  ██║
 ╚═╝  ╚═╝╚═╝  ╚═╝ ╚═════╝╚═╝  ╚═╝╚══════╝╚═╝  ╚═╝
{RESET}{GREY}        [ C O D E B R E A K E R  v 6 . 7 . 5 2 ]{RESET}
"""
    print(banner)

def draw_menu():
    clear()
    draw_banner()
    print(f"{GREY}{'─'*58}{RESET}")
    print(f"  {CYAN}SELECT DIFFICULTY LEVEL:{RESET}\n")
    rows = [
        ("1", "Easy",                    "3 digits",  "6 attempts", GREEN),
        ("2", "Normal",                  "4 digits",  "6 attempts", CYAN),
        ("3", "Hard",                    "5 digits",  "6 attempts", YELLOW),
        ("4", "Extreme",                 "6 digits",  "6 attempts", RED),
        ("5", "Impossible",              "7 digits",  "5 attempts", RED + BOLD),
        ("6", "Hollow",                  "9 digits",  "5 attempts", GREY + BOLD),
        ("7", "color 2 dir/s mr. robot", "15 digits", "2 attempts", "\033[35m" + BOLD),
    ]
    bar_map = {"3":3,"4":4,"5":5,"6":6,"7":7,"9":9,"15":15}
    for key, name, digits, attempts, color in rows:
        bar_len = bar_map[digits.split()[0]]
        bar = "█" * min(bar_len, 15)
        print(f"  {GREY}[{RESET}{WHITE}{key}{RESET}{GREY}]{RESET}  {color}{name:<24}{RESET}  "
              f"{GREY}{digits:<12}{attempts:<14}{CYAN}{bar}{RESET}")
    print(f"\n{GREY}{'─'*58}{RESET}")
    print(f"  {GREY}[{RESET}{WHITE}0{RESET}{GREY}]{RESET}  {RED}EXIT{RESET}   "
          f"{GREY}(or type 'exit' anytime){RESET}\n")

def generate_password(digits):
    """Generate a password. For <= 10 digits, all unique. For > 10, allow repeats."""
    if digits <= 10:
        nums = list(range(10))
        random.shuffle(nums)
        return [str(n) for n in nums[:digits]]
    else:
        return [str(random.randint(0, 9)) for _ in range(digits)]

def render_guess_result(guess, secret):
    """
    Returns a colored string showing the result of a guess.
    GREEN  = correct digit, correct position
    YELLOW = correct digit, wrong position
    GREY   = digit not in secret
    """
    result_parts = []
    for i, ch in enumerate(guess):
        if ch == secret[i]:
            result_parts.append(f"{BG_GREEN} {ch} {RESET}")
        elif ch in secret:
            result_parts.append(f"{BG_YELLOW} {ch} {RESET}")
        else:
            result_parts.append(f"{BG_GREY} {ch} {RESET}")
    return " ".join(result_parts)

def render_history(history, digits):
    """Render all past guesses."""
    print(f"\n  {GREY}{'─'*max(digits*6, 30)}{RESET}")
    print(f"  {CYAN}GUESS HISTORY:{RESET}")
    if not history:
        print(f"  {GREY}No guesses yet...{RESET}")
    for i, (guess, result_str) in enumerate(history, 1):
        print(f"  {GREY}#{i:02d}{RESET}  {result_str}")
    print(f"  {GREY}{'─'*max(digits*6, 30)}{RESET}\n")

def render_legend():
    print(f"  {BG_GREEN} 7 {RESET} Correct position   "
          f"{BG_YELLOW} 3 {RESET} Wrong position   "
          f"{BG_GREY} 5 {RESET} Not in code\n")

def render_attempts_bar(attempts_left, max_attempts):
    filled = attempts_left
    empty = max_attempts - attempts_left
    bar = f"{GREEN}{'█' * filled}{RESET}{RED}{'░' * empty}{RESET}"
    color = GREEN if attempts_left > 2 else YELLOW if attempts_left == 2 else RED
    print(f"  ATTEMPTS LEFT: {color}{BOLD}{attempts_left}{RESET}/{max_attempts}  [{bar}]")

def hacking_animation(success=True):
    """Quick animation on win/loss."""
    if success:
        frames = [
            f"{GREEN}>>> ACCESS GRANTED <<<{RESET}",
        ]
        for _ in range(8):
            chars = "".join(random.choice("01") for _ in range(40))
            sys.stdout.write(f"\r  {GREEN}{chars}{RESET}")
            sys.stdout.flush()
            time.sleep(0.05)
        print()
        slow_print(f"\n  {BG_GREEN} ✓ ACCESS GRANTED {RESET}", delay=0.04)
        slow_print(f"  {GREEN}System compromised. Password cracked.{RESET}", delay=0.03)
    else:
        for _ in range(6):
            chars = "".join(random.choice("!@#$%^&*") for _ in range(40))
            sys.stdout.write(f"\r  {RED}{chars}{RESET}")
            sys.stdout.flush()
            time.sleep(0.07)
        print()
        slow_print(f"\n  {BG_RED} ✗ ACCESS DENIED {RESET}", delay=0.04)
        slow_print(f"  {RED}Security lockout. Connection terminated.{RESET}", delay=0.03)

def play(difficulty_key):
    config = DIFFICULTIES[difficulty_key]
    name = config["name"]
    digits = config["digits"]
    max_attempts = config["attempts"]

    secret = generate_password(digits)
    history = []
    attempts_left = max_attempts

    
    clear()
    draw_banner()
    slow_print(f"  {CYAN}Initializing {name} protocol...{RESET}", delay=0.03)
    time.sleep(0.2)
    slow_print(f"  {GREY}vzlom sraki...{RESET}", delay=0.05)
    time.sleep(0.25)
    
    if random.random() < 0.20:
        time.sleep(0.15)
        slow_print(f"  {YELLOW}{BOLD}L L L it's me....{RESET}", delay=0.07)
        time.sleep(0.4)
    for i in range(digits):
        sys.stdout.write(f"\r  {GREY}Generating {digits}-digit cipher: "
                         + "".join([f"{GREEN}{'█'}{RESET}" if j <= i else f"{GREY}?{RESET}" for j in range(digits)])
                         + "  ")
        sys.stdout.flush()
        time.sleep(0.15)
    print(f"\n\n  {WHITE}{BOLD}CIPHER LOCK ACTIVE — CRACK THE CODE!{RESET}\n")
    time.sleep(0.5)

    while attempts_left > 0:
        clear()
        draw_banner()
        print(f"  {CYAN}MODE:{RESET} {WHITE}{BOLD}{name.upper()}{RESET}   "
              f"{CYAN}DIGITS:{RESET} {WHITE}{digits}{RESET}   ", end="")
        render_attempts_bar(attempts_left, max_attempts)

        
        slots = "  " + "  ".join([f"{GREY}[{CYAN}?{GREY}]{RESET}" for _ in range(digits)])
        print(f"\n{slots}\n")

        render_legend()
        render_history(history, digits)

       
        print(f"  {CYAN}>{RESET} Enter {digits}-digit code: ", end="")
        try:
            raw = input().strip()
        except (EOFError, KeyboardInterrupt):
            print(f"\n\n  {YELLOW}Session terminated.{RESET}\n")
            return

        
        if raw.lower() == "exit":
            farewell()
            sys.exit(0)

        
        if len(raw) != digits or not raw.isdigit():
            print(f"\n  {RED}Invalid input! Enter exactly {digits} digits (0–9).{RESET}")
            time.sleep(1.2)
            continue

        guess = list(raw)
        result_str = render_guess_result(guess, secret)
        history.append((guess, result_str))
        attempts_left -= 1

        if guess == secret:
            clear()
            draw_banner()
            render_history(history, digits)
            hacking_animation(success=True)
            print(f"\n  {GREEN}Password was: {BOLD}{''.join(secret)}{RESET}\n")
            break
        elif attempts_left == 0:
            clear()
            draw_banner()
            render_history(history, digits)
            hacking_animation(success=False)
            print(f"\n  {RED}The code was: {BOLD}{''.join(secret)}{RESET}\n")
            break
        else:
            
            sys.stdout.write(f"\r  {YELLOW}Processing...{RESET}   ")
            sys.stdout.flush()
            time.sleep(0.4)

   
    print(f"\n  {GREY}[{RESET}{WHITE}R{RESET}{GREY}]{RESET} Play again  "
          f"{GREY}[{RESET}{WHITE}M{RESET}{GREY}]{RESET} Main menu  "
          f"{GREY}[{RESET}{WHITE}Q / exit{RESET}{GREY}]{RESET} Quit")
    print(f"\n  {CYAN}>{RESET} ", end="")
    try:
        choice = input().strip().upper()
    except (EOFError, KeyboardInterrupt):
        choice = "Q"

    if choice in ("Q", "EXIT"):
        farewell()
        sys.exit(0)
    elif choice == "R":
        play(difficulty_key)

def farewell():
    clear()
    draw_banner()
    slow_print(f"  {GREY}ending vzlom zhopi...{RESET}", delay=0.05)
    time.sleep(0.2)
    slow_print(f"  {CYAN}Closing secure tunnel...{RESET}", delay=0.03)
    time.sleep(0.3)
    slow_print(f"  {GREY}All traces erased. Stay ghost.{RESET}", delay=0.03)
    print()
    time.sleep(0.5)

def main():
    while True:
        draw_menu()
        print(f"  {CYAN}>{RESET} ", end="")
        try:
            choice = input().strip()
        except (EOFError, KeyboardInterrupt):
            farewell()
            sys.exit(0)

        if choice in ("0", "exit", "EXIT", "Exit"):
            farewell()
            sys.exit(0)
        elif choice in DIFFICULTIES:
            play(choice)
        else:
            print(f"\n  {RED}Unknown command. Try again.{RESET}")
            time.sleep(1)

if __name__ == "__main__":
    main()