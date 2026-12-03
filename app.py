
import streamlit as st

from analyzer import analyze_text
from ai_analyzer import analyze_content
from source_checker import verify_sources


# PAGE CONFIGURATION
st.set_page_config(
    page_title="VERITAS AI",
    page_icon="🔎",
    layout="centered"
)


# HEADER
st.title("🔎 VERITAS AI")
st.subheader("Think before you believe.")

st.write(
    "Analyze information using mathematics, "
    "artificial intelligence and source verification."
)

st.divider()


# TEXT INPUT
text = st.text_area(
    "Paste your information here:",
    height=200,
    placeholder="Enter your text..."
)


# ANALYZE BUTTON
if st.button("Analyze Information", type="primary"):

    if not text.strip():

        st.warning("Please enter some text.")

    else:

        with st.spinner("Analyzing your information..."):

            # PART 1: MATHEMATICAL ANALYSIS
            result = analyze_text(text)

            # PART 2: AI ANALYSIS
            words = [
                word for word in text.split()
                if not word.lower().startswith(
                    ("http://", "https://", "www.")
                )
                and any(char.isalpha() for char in word)
            ]

            if words:

                try:
                    ai_result = analyze_content(text)
                    ai_error = None

                except Exception as error:
                    ai_result = None
                    ai_error = str(error)

            else:
                ai_result = None
                ai_error = "Please enter information, not only a URL."

            # PART 3: SOURCE VERIFICATION
            try:
                source_results = verify_sources(text)
                source_error = None

            except Exception as error:
                source_results = []
                source_error = str(error)


        # SECTION 1: MATHEMATICAL ANALYSIS
        st.divider()
        st.header("1. Credibility Indicators")

        st.metric(
            "Indicators Score",
            str(result["score"]) + "/100"
        )

        st.progress(result["score"] / 100)

        st.subheader(result["level"])

        st.caption(
            "This score measures textual indicators, "
            "not the probability that the claim is true."
        )

        # SCORE CALCULATION
        st.subheader("Score Calculation")

        if result["details"]:
            for item in result["details"]:
                st.write("•", item)
        else:
            st.info("No indicators detected.")

        # POSITIVE INDICATORS
        st.subheader("Positive Indicators")

        if result["positive"]:
            for item in result["positive"]:
                st.success(item)
        else:
            st.info("No positive indicators detected.")

        # WARNING INDICATORS
        st.subheader("Warning Indicators")

        if result["warnings"]:
            for item in result["warnings"]:
                st.warning(item)
        else:
            st.info("No warning indicators detected.")

        # UNCERTAINTIES
        st.subheader("Uncertainties")

        if result["uncertainties"]:
            for item in result["uncertainties"]:
                st.info(item)
        else:
            st.info("No uncertainties detected.")


        # SECTION 2: GEMINI AI ANALYSIS
        st.divider()
        st.header("2. Gemini AI Analysis")

        if ai_result:

            # MAIN CLAIM
            st.subheader("Main Claim")
            st.info(ai_result["main_claim"])

            # SOURCE REFERENCE
            st.subheader("Source References")

            if ai_result["source_reference"]:
                for item in ai_result["source_reference"]:
                    st.write("•", item)
            else:
                st.info("No source references mentioned.")

            st.caption(
                "A mentioned source is not automatically proof "
                "of the claim."
            )

            # ACTUAL EVIDENCE
            st.subheader("Actual Evidence")

            if ai_result["evidence"]:
                for item in ai_result["evidence"]:
                    st.success(item)
            else:
                st.info(
                    "No concrete supporting evidence identified "
                    "in the provided text."
                )

            # MISLEADING LANGUAGE
            st.subheader("Potentially Misleading Language")

            if ai_result["misleading"]:
                for item in ai_result["misleading"]:
                    st.warning(item)
            else:
                st.info("No potentially misleading expressions detected.")

            # MISSING INFORMATION
            st.subheader("Missing Information")

            if ai_result["missing"]:
                for item in ai_result["missing"]:
                    st.info(item)
            else:
                st.info("No missing information identified by the AI.")

            # VERIFICATION STATUS
            st.subheader("Verification Status")

            st.warning(
                ai_result["verification_status"]
            )

            # AI EXPLANATION
            st.subheader("AI Explanation")
            st.write(ai_result["explanation"])

        else:
            st.error("AI Analysis could not be completed.")
            st.caption(ai_error)


        # SECTION 3: SOURCE VERIFICATION
        st.divider()
        st.header("3. Source Verification")

        if source_error:
            st.error("Source verification error:")
            st.caption(source_error)

        elif source_results:

            for source in source_results:

                st.write("**URL:**", source["url"])

                status = source["status"]

                if status == "Accessible":
                    st.success(status)

                elif status in [
                    "Access restricted",
                    "Redirect",
                    "Timeout"
                ]:
                    st.warning(status)

                else:
                    st.error(status)

                st.caption(source["details"])

                st.write(
                    "**Domain:**",
                    source.get("domain", "Unknown")
                )

                st.write(
                    "**Source Type:**",
                    source.get("source_type", "Unknown source")
                )

                st.info(
                    source.get(
                        "source_indicator",
                        "No source classification available."
                    )
                )

                st.divider()

        else:
            st.info("No URLs detected in the text.")


        # FINAL DISCLAIMER
        st.divider()

        st.warning(
            "VERITAS AI provides mathematical indicators, "
            "AI-assisted analysis and basic URL checks. "
            "The score is not a probability of truth. "
            "An accessible URL or recognized institutional "
            "domain does not prove that a claim is correct. "
            "Independent human verification is still necessary."
        )


# FOOTER
st.divider()

st.caption(
    "VERITAS AI | AT2S Challenge | Think before you believe."
)
