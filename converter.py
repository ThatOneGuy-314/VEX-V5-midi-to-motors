
import pretty_midi
import sys

CONVERSION = 0.192833
OUTPUT = "main.cpp"

def convert_midi(filename):
    midi = pretty_midi.PrettyMIDI(filename)

    notes = []

    # Collect MIDI notes
    for instrument in midi.instruments:
        for note in instrument.notes:
            frequency = pretty_midi.note_number_to_hz(note.pitch)
            rpm = frequency * CONVERSION

            notes.append((
                note.start,
                note.end,
                rpm
            ))

    notes.sort(key=lambda n: n[0])

    # Convert notes into timed events
    events = []
    current_time = 0.0

    for start, end, rpm in notes:
        if start > current_time:
            events.append((
                0.0,
                round((start - current_time) * 1000)
            ))

        events.append((
            rpm,
            round((end - start) * 1000)
        ))

        current_time = max(current_time, end)

    # Generate VEX C++ program
    with open(OUTPUT, "w") as f:
        f.write('''#include "vex.h"

using namespace vex;

brain Brain;
motor MusicMotor(PORT1, gearSetting::ratio18_1, false);

struct Note {
    double rpm;
    int duration;
};

Note song[] = {
''')

        for rpm, duration in events:
            f.write(
                f"    {{{rpm:.4f}, {duration}}},\n"
            )

        f.write('''};

const int songLength = sizeof(song) / sizeof(song[0]);

int main() {

    MusicMotor.setStopping(coast);

    for (int i = 0; i < songLength; i++) {
        if (song[i].rpm == 0) {
            MusicMotor.stop();
        }
        else {
            MusicMotor.setVelocity(song[i].rpm, rpm);
            MusicMotor.spin(forward);
        }

        wait(song[i].duration, msec);
    }

    MusicMotor.stop();

    return 0;
}
''')

    print(f"Generated {OUTPUT}")
    print(f"Events: {len(events)}")

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python converter.py input.mid")
        sys.exit(1)

    convert_midi(sys.argv[1])
