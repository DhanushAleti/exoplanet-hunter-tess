import streamlit as st
import matplotlib.pyplot as plt
from src.hunt import hunt  # import your existing hunt()


st.title("Exoplanet Hunter – TESS / Lightkurve")
st.write("Search for repeating transit signals in NASA TESS data using Lightkurve.")


star_name = st.text_input("Star name", value="Pi Mensae")

if st.button("Run hunt"):
    if not star_name.strip():
        st.warning("Please enter a star name.")
    else:
        with st.spinner(f"Hunting for transits around {star_name}..."):
            result = hunt(star_name)

        if result is None:
            st.error(f"No TESS data found for '{star_name}'. Try another target.")
        else:
            period = result["period"]
            depth = result["depth"]
            power = result["power"]
            tic_id = result["tic_id"]

            st.success("Hunt completed.")
            st.write(f"**Star:** {star_name}")
            st.write(f"**TIC ID:** {tic_id}")
            st.write(f"**Best period:** {period:.4f} days")
            st.write(f"**Transit depth:** {depth:.5f} ({depth * 100:.3f} percent)")
            st.write(f"**BLS power score:** {power:.4f}")

            # Plot folded light curve
            flat = result["flat"]
            period_value = getattr(period, "value", period)
            t0 = result["t0"]

            folded = flat.fold(period=period_value, epoch_time=t0)

            fig, ax = plt.subplots(figsize=(8, 4))
            folded.scatter(ax=ax, s=1, color="gray")
            folded.bin(time_bin_size=10 / 60 / 24).plot(ax=ax, color="red", lw=2)

            ax.set_xlabel("Phase [days]")
            ax.set_ylabel("Normalized flux")
            ax.set_title(f"Folded transit for {star_name}")

            st.pyplot(fig)