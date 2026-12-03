use std::fmt::Display;

#[derive(Debug, PartialEq)]
enum State {
    Ready,
    Waiting,
}

trait Label<'a> {
    fn label(&self) -> &'a str;
}

struct Entry<'a, T: Display> {
    label: &'a str,
    value: T,
}

impl<'a, T: Display> Label<'a> for Entry<'a, T> {
    fn label(&self) -> &'a str {
        self.label
    }
}

macro_rules! describe {
    ($entry:expr) => {
        format!("{} = {}", $entry.label(), $entry.value)
    };
}

async fn render(entry: &Entry<'_, u32>, state: State) -> Option<String> {
    if state == State::Ready {
        Some(describe!(entry))
    } else {
        None
    }
}

fn main() {
    let entry = Entry { label: "rats", value: 26 };
    let ready = render(&entry, State::Ready);
    let waiting = render(&entry, State::Waiting);
    drop((ready, waiting));
}
