from __future__ import annotations

from enum import Enum


class LessonMode(str, Enum):
    TOPIC = "topic"
    QUESTION = "question"
    SLIDES = "slides"

    @property
    def prompt_file(self) -> str:
        return {
            LessonMode.TOPIC: "curriculum.txt",
            LessonMode.QUESTION: "question.txt",
            LessonMode.SLIDES: "slides.txt",
        }[self]

    @property
    def label(self) -> str:
        return {
            LessonMode.TOPIC: "Topic lesson",
            LessonMode.QUESTION: "Question walkthrough",
            LessonMode.SLIDES: "Slides to video",
        }[self]
