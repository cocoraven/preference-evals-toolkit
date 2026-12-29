"""Sticky state audit: a failed setup step poisons the next task.

Synthetic stub, logic only. No model or dataset. A wrapper that sets
state before validation and never rolls back on error does not just
fail once: it silently changes what every later prompt looks like.
Pattern read in EleutherAI/lm-evaluation-harness issue #5162, where
an open PR (#5164) already carries the fix, so this example audits
the failure mode instead of duplicating that contribution.
"""


class BuggyWrapper:
    def __init__(self):
        self.chat_applied = False
        self.tokenizer = "tok"
        self.processor = "proc"

    def apply_chat_template(self, fail=False):
        self.chat_applied = True
        if fail:
            raise ValueError("template failed")
        return "rendered"

    def chat_template(self, fail=False):
        _tokenizer = self.tokenizer
        self.tokenizer = self.processor
        if fail:
            raise ValueError("bad template")
        self.tokenizer = _tokenizer
        return "template"


class FixedWrapper:
    def __init__(self):
        self.chat_applied = False
        self.tokenizer = "tok"
        self.processor = "proc"

    def apply_chat_template(self, fail=False):
        if fail:
            raise ValueError("template failed")
        result = "rendered"
        self.chat_applied = True
        return result

    def chat_template(self, fail=False):
        _tokenizer = self.tokenizer
        self.tokenizer = self.processor
        try:
            if fail:
                raise ValueError("bad template")
            return "template"
        finally:
            self.tokenizer = _tokenizer


def audit(wrapper_cls):
    wrapper = wrapper_cls()
    try:
        wrapper.apply_chat_template(fail=True)
    except ValueError:
        pass
    try:
        wrapper.chat_template(fail=True)
    except ValueError:
        pass
    return wrapper.chat_applied, wrapper.tokenizer


def main():
    buggy_flag, buggy_tok = audit(BuggyWrapper)
    fixed_flag, fixed_tok = audit(FixedWrapper)
    print("sticky state audit (stub, no model run)")
    print(f"buggy: chat_applied_after_error={buggy_flag} tokenizer_after_error={buggy_tok}")
    print(f"fixed: chat_applied_after_error={fixed_flag} tokenizer_after_error={fixed_tok}")
    print("a failed setup that mutates state changes the next task's prompt")
    print("the formatting layer is part of the measurement")


if __name__ == "__main__":
    main()
