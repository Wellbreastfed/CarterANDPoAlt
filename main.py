import csv

from geocoding_module import Geolocation
#Test bot to test myself on what I don't know and need to study."
##################################### ST1 #########################################

ST1_questions  = [
"1. What type of filter is used in channel to traps to block some frequencies from arriving at the customer premises?",

"2. What is a common solution when congestion from modem activity and traffic becomes unacceptable in a HFC?",

"3. In the tree-and-branch architecture, how is the downstream signal from the trunk fed to the distribution branches?",

"4. What technologies are defined in DOCSIS 4.0 to help sustain the HFC infrastructure for several more years?",

"5. How can a less-experienced technician identify what non-standard symbols on the network design maps represent?",

"6. What is the RF distribution tap value indicated on the tap face plate by a sticker or number stamped into the housing?",

"7. How can a distribution amplifier be identified in the network or on a network design map?",

"8. what is spliced into the hardline coaxial cable to combine the AC power with the transported RF signal in an HFC network?",

"9. What test instrument sends out a test signal and displays any reflections caused by impedance mismatches in the cable that are characteristic of cable faults?",

"10. What should you be looking for when analyzing the network design maps to troubleshoot a problem?",

"11. What is required for checking the physical network integrity when maintaining the coaxial cable network?",

"12. Because field employees are frequently working without supervision, what must cable operators do to remind and help employees make the safest decisions?",

"13. The Occupational Safety & Health Administration (OSHA) requires the cable operator to provide its field workforce regular safety training on which topics?",

"14. In addition to fines for noncompliance with leakage rules, what band of frequencies used by broadband cable operators can be shut down until the signal leakage is repaired?",

"15. The Federal Communications Commission (FCC) requires that signal leaks of what intensity and greater must be logged and repaired?",

"16. Intended to reduce disruption of service to customers, what area should be the priority for preventive maintenance?",

"17. What is the difference between a digital multimeter (DMM) that measures and displays average alternating current voltage (ACV) and true root mean square (RMS) DMM?",

"18. What is a cable network best practice that can reduce the damage and danger of lightning to both property and life?",

"19. he Proactive Network Maintenance (PNM) specification is defined in what other specification?",

"20. There are many ways that broadband cable signals can be pirated, or taken without compensation to the cable operator. Which of the following is an example of passive piracy?",

"21. How does encrypting all the digital TV (DTV) channels and service tiers defend against passive pirates?",

"22. What forces AC to flow through a circuit?",

"23. How is the AC voltage from a generator accessed?",

"24. To transport electric power efficiently, what power line voltage-current combination would deliver the same amount of power as 10 amps and 10,000 volts, but with the least conductor loss?",

"25. Which sine wave frequency has the shortest wavelength?",

"26. What defines the period of a sine wave?",

"27. What is the sine wave phase angle?",

"28. What is the peak value of a sine wave?",

"29. What is defined as the most positive or negative point of each sine wave half cycle?",

"30. What is a characteristic of the quasi-square wave produced by the ferroresonant transformer in HFC network power supplies?",

"31. Which form of fluctuating DC is a symptom of a malfunctioning DC power supply in HFC amplifiers and fiber nodes?",

"32. In a resistive alternating current (AC) circuit, what is the magnitude of the current directly proportional to when the resistance remains the same?",

"33. Unless specified otherwise, what does I=E/R for a resistive AC circuit is assumed to mean?",

"34. How does the power waveform of a resistive AC circuit compare to the voltage and current sine waves?",

"35. Where is the density of eddy currents in a conductor the greatest, causing the skin effect?",

"36. Compared to DC, what does the skin effect do to the cross-sectional area and AC flow capacity of the conductor?",

"37. In addition to being less expensive than cable with a solid copper center conductor, what other benefit does a steel or aluminum conductor core provide?",

"38. What is the value of the current in a resistive alternating current (AC) circuit when: (1) the effective voltage is 120 volts; (2) the resistance of the source is 3 ohms; (3) the resistance of the conductors is 2 ohms; and (4) the resistance of the load is 5 ohms?",

"39. In a resistive AC with all the resistance in series, what is known?",

"40. When drawn as a resistive AC circuit, most HFC networks are what?",

"41. What is the power loss in coaxial cable when: (1) the current flow through the coaxial cable is 5 amperes; (2) the coaxial cable loop resistance is 0.9345 ohms; and (3) the alternating current (AC) power source has an effective voltage of 60 volts?",

"42. What is inductance?",

"43. What is generated when the magnetic field around an inductor collapses?",

"44. What units are used to express inductance",

"45. What is the induction of emf into an inductor from the changing magnetic field around another inductor that encircles, or link, the turns of the inductors called?",

"46. What is the opposition to AC above the resistance to the inductor of DC called?",

"47. What is the relationship of the inductive reactance of an inductor and frequency?",

"48. When a circuit has several inductors, how is the total inductive reactance calculated?",

"49. What enables a transformer to transfer electrical energy from circuit to another",

"50. For the power in the primary and secondary windings of a transformer to remain equal, what must the current in the secondary windings do when voltage is stepped up?",
]

ST1_options = [
#1. What type of filter is used in channel to traps to block some frequencies from arriving at the customer premises?
[
"low-pass filters ",
"high-pass filters ",
"notch filters ",
"band stop filters " #CORRECT ANSWER
],

#2. What is a common solution when congestion from modem activity and traffic becomes unacceptable in a HFC?
[
"adding additional downstream channels ",
"upgrading cable modems to newer models ",
"Node splitting, the subdividing of serving areas into two more smaller serving areas. ", #CORRECT ANSWER
"increasing amplifier output levels "
],

#3. In the tree-and-branch architecture, how is the downstream signal from the trunk fed to the distribution branches?
[
"the trunk cable directly feeds each distribution line ",
"Within each trunk amplifier, a portion of the downstream is fed to a bridger amplifier to boost the signal before being split and routed to the distribution branches. ", #CORRECT ANSWER
"signals are passively split without amplification ",
"fiber nodes directly supply all distribution branches "
],

#4. What technologies are defined in DOCSIS 4.0 to help sustain the HFC infrastructure for several more years?
[
"FXD and ESD ", #CORRECT ANSWER
"OFDMA and QAM ",
"SC-QAM and ATDMA ",
"FDX only "
],

#5. How can a less-experienced technician identify what non-standard symbols on the network design maps represent?
[
"by comparing the symbols to field equipment ",
"by asking a supervisor for clarification ",
"by referencing previous design maps ",
"the legend at the bottom of the network design map symbols, cable types, and amplifier data " #CORRECT ANSWER
],

#6. What is the RF distribution tap value indicated on the tap face plate by a sticker or number stamped into the housing?
[
"the signal loss between the tap downstream input port and the tap ports. ", #CORRECT ANSWER
"the amount of forward amplifier gain ",
"the spacing distance between taps ",
"the upstream return loss value "
],

#7. How can a distribution amplifier be identified in the network or on a network design map?
[
"it is always mounted at the end of a line ",
"the distribution amplifier has multiple downstream outputs ", #CORRECT ANSWER
"it only feeds one customer drop ",
"it does not pass AC power "
],

#8. what is spliced into the hardline coaxial cable to combine the AC power with the transported RF signal in an HFC network?
[
"a directional coupler ",
"a splitter ",
"a line extender ",
"a power inserter " #CORRECT ANSWER
],

#9. What test instrument sends out a test signal and displays any reflections caused by impedance mismatches in the cable that are characteristic of cable faults?
[
"TDR ", #CORRECT ANSWER
"spectrum analyzer ",
"signal level meter ",
"optical power meter "
],

#10. What should you be looking for when analyzing the network design maps to troubleshoot a problem?
[
"the closest amplifier to the customer ",
"the total length of the cable run ",
"the number of customer drops ",
"The Device common to those customers affected before traveling to make signal status checks ", #CORRECT ANSWER
],

#11. What is required for checking the physical network integrity when maintaining the coaxial cable network?
[
"being observant and performing some minor tasks while engaged in regular scheduled activities " #CORRECT ANSWER
"only performing inspections during outages ",
"using test equipment exclusively ",
"replacing cable at fixed intervals "
],

#12. Because field employees are frequently working without supervision, what must cable operators do to remind and help employees make the safest decisions?
[
"require daily supervisor check-ins ",
"post warning signs at job sites ",
"provide safety training regularly ", #CORRECT ANSWER
"limit the tasks employees can perform alone "
],

#13. The Occupational Safety & Health Administration (OSHA) requires the cable operator to provide its field workforce regular safety training on which topics?
[
"only electrical safety ",
"None, OSHA expects employers (cable operators) to use reason and procedure to determine what training is relevant, necessary, and appropriate for their employees ", #CORRECT ANSWER
"only fall protection ",
"only ladder safety "
],

#14. In addition to fines for noncompliance with leakage rules, what band of frequencies used by broadband cable operators can be shut down until the signal leakage is repaired?
[
"108-137 ", #CORRECT ANSWER
"54-88 ",
"174-216 ",
"450-550 "
],

#15. The Federal Communications Commission (FCC) requires that signal leaks of what intensity and greater must be logged and repaired?
[
"10 microvolts per meter measured at 1 meter ",
"50 microvolts per meter at the tap ",
"5 microvolts per meter at ground level ",
"20 microvolts per meter(uV/m), 3 meters from the leak " #CORRECT ANSWER
],

#16. 
[
"Headend equipment and signals originating in the headend that go to all customers are considered the most critical ", #CORRECT ANSWER
"customer drop cables ",
"individual set-top boxes ",
"return path amplifiers "
],

#17.
[
"a true RMS DMM reads higher than actual voltage ",
"average and true RMS DMMs display identical readings ",
"the DMM that measures and displays average ACV that is approximately 10% higher than what is present and displayed by a true RMS DMM. ", #CORRECT ANSWER
"a true RMS DMM cannot measure AC voltage "
],

#18. 
[
"Bonding and grounding of the cable network. ", #CORRECT ANSWER
"installing surge protectors at every tap ",
"increasing amplifier spacing ",
"using fiber instead of coax "
],

#19. 
[
"the SCTE operating standard ",
"the Data Over Cable Service Interface Specification (DOCSIS) ", #CORRECT ANSWER
"the IEEE Ethernet standard ",
"the MPEG transport specification "
],

#20. 
[
"unauthorized cable splicing by contractors ",
"using illegal descramblers ",
"Someone moves into an apartment and broadband service is already active without establishing an account ", #CORRECT ANSWER
"cloning cable modem MAC addresses "
],


#21. 
[
"Unauthorized cable signal reception is possible without equipment ",
"a set-top box (STB) or TV with an authorized CableCard assigned to the customer account is required for reception. ", #CORRECT ANSWER
"All digital channels are always available regardless of equipment ",
"Any TV can receive encrypted signals without authorization "
],

#22. 
[
"A direct current source ",
"A step-up transformer ",
"A polarity changing voltage ", #CORRECT ANSWER
"A variable resistor in series "
],

#23. 
[
"Using a rotary transformer to maintain AC continuity ",
"Through a wireless coupling system ",
" ",
"Through slip rings that maintain physical contact with stationary brushes that can be connected directly to a circuit." #CORRECT ANSWER
],

#24. 
[
"1 amp at 50,000 volts ",
"0.5 amps 60,000 volts ",
"2 amps 50,000 volts ", #CORRECT ANSWER
"5 amps 25,000 volts "
],

#25. 
[
"850 MHz ",
"700 MHz ",
"750 MHz ", #CORRECT ANSWER
"900 MHz "
],

#26. 
[
"the frequency of the waveform ",
"the amplitude of the waveform ",
"the wavelength of the signal ",
"The time that it takes for a completion of one cycle of the signal "#CORRECT ANSWER
],

#27. 
[
"the phase difference between voltage and current ",
"the angular velocity of the signal ",
"the period of the sine wave ",
"the distance in degrees from the 0 reference point to any other point on the waveform. " #CORRECT ANSWER
],

#28. 
[
"the instantaneous amplitude at zero crossing ",
"the RMS value of the waveform ",
"the average voltage level ",
"The most positive or negative level of each sine wave half cycle. " #CORRECT ANSWER
],

#29. 
[
"RMS Value ",
"Average Value ",
"Peak Value ", #CORRECT ANSWER
"Instantaneous Value "
],

#30. 
[
"The waveform becomes square at high loads ",
"Distortion increases with decreasing load ",
"The quasi-square wave edges become more rounded as the load increases ", #CORRECT ANSWER
"Frequency of oscillation decreases "
],

#31. 
[
"DC ripple ",
"Voltage spike ",
"AC ripple ", #CORRECT ANSWER
"Transient surge "
],

#32. 
[
"The resistance of the conductor ",
"The inductance of the circuit ",
"The capacitance in series ",
"The magnitude of the voltage. " #CORRECT ANSWER
],

#33. 
[
"Veff=Ieff*R ",
"Ieff=Eeff/R ", #CORRECT ANSWER
"V=IR ",
"E=I/R "
],

#34. 
[
"Voltage leads the current by 90 degrees ",
"Only one positive and one negative half-cycle exist ",
"The AC wave form has two positive half-cycles and two positive peaks ", #CORRECT ANSWER
"Current and voltage are always in phase "
],

#35. 
[
"Near the outer conductor surface ",
"Evenly throughout the conductor ",
"Inside the magnetic field rings in the central part of the conductor ", #CORRECT ANSWER
"Only at the corners of the conductor "
],

#36. 
[
"The conductor heats up and resistance drops ",
"The cross-sectional area and AC flow of the conductor are reduced ", #CORRECT ANSWER
"Skin effect is eliminated ",
"Current flows more efficiently "
],

#37. 
[
"They increase the overall conductor resistance ",
"They reduce the magnitude of the eddy currents and skin effect on the conductor. ", #CORRECT ANSWER
"They increase capacitance between conductors ",
"They allow higher AC frequency throughput "
],

#38. 
[
"10.0 amps ",
"12.0 amps ", #CORRECT ANSWER
"15.0 amps ",
"8.5 amps "
],

#39. 
[
"The voltage across all resistors is equal ",
"Resistance drops in series ",
"Current divides among the resistances ",
"The current through all the resistance is the same. " #CORRECT ANSWER
],

#40. 
[
"All equipment is powered in parallel only ",
"A combination of equipment powered in series and in parallel ", #CORRECT ANSWER
"Series-only configuration ",
"Random connection configuration "
],

#41. 
[
"20.15 watts ",
"25.00 watts ",
"18.75 watts ",
"23.36 watts " #CORRECT ANSWER
],

#42. 
[
"The property by which voltage and current is induced into a circuit by changing a magnetic field ", #CORRECT ANSWER
"The resistance offered by a conductor to AC ",
"Energy stored in an electric field ",
"Capacitance effect of the circuit "
],

#43. 
[
"An induced current that aids the applied voltage ",
"A voltage spike across the inductor ",
"An opposing voltage called CEMF that is proportional to the rate of the changing current. ", #CORRECT ANSWER
"A current surge in the circuit "
],

#44. 
[
"Farad (F) ",
"Tesla (T) ",
"The Henry (H) ", #CORRECT ANSWER
"Ohm (Ω) "
],

#45. 
[
"Self-inductance ",
"Inductive coupling ",
"Electromagnetic induction ",
"Mutual Inductance " #CORRECT ANSWER
],

#46. 
[
"Capacitive Reactance ",
"Inductive Reactance ", #CORRECT ANSWER
"Resistive Impedance ",
"Series Reactance "
],

#47. 
[
"Inductive reactance decreases with frequency ",
"Inductive reactance is frequency independent ",
"The higher the frequency, the higher the inductive reactance ", #CORRECT ANSWER
"Inductive reactance is maximum at DC "
],

#48. 
[
"The same way the total resistance of resistors in a circuit is determined ", #CORRECT ANSWER
"By summing the voltage drops across each inductor ",
"By multiplying each reactance together ",
"By averaging the reactances "
],

#49. 
[
"Self-inductance ",
"Series inductance ",
"Mutual inductance ", #CORRECT ANSWER
"Parallel inductance "
],

#50. 
[
"The current in the secondary windings must step up proportionally to the voltage increase ",
"The current in the secondary windings must step down in proportion to the voltage increase ", #CORRECT ANSWER
"The voltage remains constant regardless of current ",
"The current in the primary winding must match the secondary current "
]

]

ST1_answers = [
"D", "C", "B", "A", "D", #5
"A", "B", "D", "B", "D", #10
"A", "C", "B", "A", "D", #15 
"A", "C", "A", "B", "C", #20
"B", "C", "D", "C", "B", #25
"D", "A", "D", "C", "A", #30
"C", "D", "A", "D", "C", #35
"A", "B", "A", "D", "B", #40
"D", "A", "C", "B", "D", #45
"B", "C", "A", "C", "B", #50
]

###############################SST1 Test############################################

###############################SST2 test############################################

ST2_questions  = [
"1. What characteristics of ferrite allows its use as core material in RF applications?",

"2. How do you obtain the simplest form of capacitance?",

"3. Which element likely has distributed capacitance?",

"4. What is the ratio of the charge transferred between the capacitor plates to the potential difference between the plates?",

"5. How else can a capacitance of 243 nanofarads (nF) be expressed?",

"6. What happens when you apply the direct current (DC) voltage of a battery to the conductive plates of a capacitor?",

"7. What is 1 time constant (1T) of a capacitor?",

"8. Why is the total capacitive reactance of a network of capacitors connected in parallel calculated by adding their reactance together like a series of resistors?",

"9. What do you call the maximum voltage that a given capacitor can handle?",

"10. Which type of capacitor is constructed like a paper capacitor but with different dielectric, and is available with either axial or radial leads?",

"11. Which type of capacitor is likely used in a low frequency AC circuit where the maximum breakdown voltage is from 200 volts to 1,600 volts?",

"12. Compared to a solid copper conductor, which property about a copper clad aluminum (CCA) center conductor is correct?",

"13. In hardline coaxial cable, what is the most common dielectric material?",

"14. In aerial installations, why do cable manufacturers recommend that expansion loops be formed in hardline coaxial cable?",

"15. Why was the impedance for the broadband cable industry standardized at 75 ohms?",

"16. What is the coaxial cable velocity of propagation (VoP)?",

"17. If the attenuation through a 100 ft. span of 0.750 MC2 coaxial cable is 2.5 dB at 75 MHz, what will be the approximate attenuation at 300 MHz?",

"18. What is the attenuation through 1,600 feet of 0.750 cable at 600 MHz and 120° F, when at 68° F and 600 MHz the cable attenuation rate is 1.31 decibels (dB) per 100 feet? (Be sure to factor in the higher temperature.)",

"19. What happens when there is an impedance mismatch between the coaxial cable and the load?",

"20. What is the return loss in coaxial cable?",

"21. How can signal leaks (egress) from hardline coaxial cable occur?",

"22. Why are pin-type hardline connectors the preferred type of connector for attaching hardline coaxial cable to equipment housings in today's networks?",

"23. What type of adapter is used for permanent or temporary jumper installation in place of damaged hardline coaxial cable or equipment hookup?",

"24. What should be worn when cutting and preparing hardline coaxial cable for connector attachment?",

"25. How should a knife be used when preparing hardline coaxial cable for connector attachment?",

"26. What is a consequence of cutting hardline coaxial cable with conventional side cutters?",

"27. When using a single-purpose coring tool, what is done before the coring tool can be used to cut and remove the dielectric?",

"28. If the hardline coaxial cable center conductor is too short after coring the dielectric with a combination coring tool, what should be done?",

"29. What is different about preparing QR hardline coaxial cable for connector installation compared to all other types?",

"30. What can be said about a straight splice connector?",

"31. How far beyond a pin connector should the shrink tubing overlap the coaxial cable?",

"32. What happens when AC is applied to an inductor?",

"33. What is the cemf reaction that opposes a change in current flow through an inductor called?",

"34. Why does it appear that a capacitor passes AC, but blocks DC?",

"35. How does capacitive reactance oppose a changing applied voltage?",

"36. Why is the circuit impedance dependent on the AC frequency?",

"37. What is the bandwidth of a resonant circuit?",

"38. In a resonant circuit, what property is adjusted to achieve the desired bandwidth?",

"39. What does a filter with enhanced flatness across the top, and sharpness at the edge of the bandwidth passed by the filter contain?",

"40. What property of a filter with inductors (L) and capacitors (C) can stretch and distort digital TV data pulses, making it difficult for the receiver to recover the signal?",

"41. What do all hardline splitter, directional coupler, power inserter, and distribution tap housings have on the back?",

"42. What can be done when installing hardline splitters, directional coupler, power inserters, and distribution taps in tight quarters, such as in a pedestal?",

"43. What is on the interior side of the faceplate in a hardline splitter, directional coupler, power inserter, and distribution tap?",

"44. In a directional coupler, what is the relationship of the insertion loss between the directional coupler input and through ports, and the amount of signal tapped off from the input?",

"45. What elements in a splitter and directional coupler serves, among other functions, to determine to which ports 60/90 VAC is sent?",

"46. What must be done when measuring the port-to-port isolation between the output ports of a splitter or directional coupler?",

"47. How much does a power inserter impact the RF Radio frequency in a network?",    

"48. Which of the following describes a power inserter?",

"49. Which characterizes a feed-through distribution tap?",

"50. Why is it necessary that feed-through distribution taps pass AC?",
]

ST2_options = [

#1. 
[
"High magnetic permeability for improved low-frequency operation ",
"Reduces electromagnetic interference (EMI) in power circuits ",
"Low electrical conductivity for less internal power loss at RF than other iron-core transformers. ", #CORRECT ANSWER
"Minimizes hysteresis losses in AC power applications "],

#2. 
[
"Placing two conductors in series to create a voltage divider ",
"Using a magnetic field between metal plates ",
"Storing charge on a single metal plate ",
"using two parallel metal plates separated by an insulator "], #CORRECT ANSWER


#3. 
[
"Coaxial cable ", #CORRECT ANSWER
"Twisted pair wire ",
"Ribbon cable ",
"Optical fiber "],


#4. 
[
"Conductance ",
"Inductance ",
"Capacitance ", #CORRECT ANSWER
"Resistance "],


#5. 
[
"243 picofarads (pF) ",
"0.0243 farads (F) ",
"243 microfarads (uF) ",
"0.243 microfarads (uF) "], #CORRECT ANSWER


#6. 
[
"The plates remain neutral, storing no charge ",
"the plate connected o the positive battery terminal becomes positively charged as electrons, attracted by the positive voltage, flow from the plate. ", #CORRECT ANSWER
"Electrons accumulate on both plates equally ",
"The capacitor becomes a short circuit "],


#7. 
[
"One complete charge and discharge cycle ",
"The voltage reaches 100% of the source voltage ",
"Approximately 63% of the source voltage, the product of the circuit (R) and the capacitance (C) of the capacitor (R x C) ", #CORRECT ANSWER
"The voltage reaches half of the source voltage "],


#8. 
[
"Capacitors in parallel act like one large capacitor whose plate area is equal to the sum of the conductive plate areas of the individual capacitors. ", #CORRECT ANSWER
"Capacitors in parallel reduce total capacitance ",
"Total capacitance is the product of individual capacitances ",
"Capacitors in parallel increase resistance in the circuit "],


#9. 
[
"The maximum current the capacitor can handle ",
"The dielectric breakdown voltage ",
"The rated capacitance in farads ",
"the working voltage."], #CORRECT ANSWER


#10. 
[
"a plastic-film capacitor ", #CORRECT ANSWER
"a ceramic capacitor ",
"a mica capacitor ",
"a tantalum capacitor "],


#11. 
[
"An electrolytic capacitor ",
"a paper capacitor ", #CORRECT ANSWER
"A ceramic capacitor ",
"A plastic-film capacitor "],


#12. 
[
"Copper has lower attenuation at high frequencies than CCA ",
"CCA center conductors are more flexible than solid copper ",
"CCA cannot be used for high-frequency signals ",
"The CCA center conductor has almost equal attenuation at high frequencies "], #CORRECT ANSWER


#13. 
[
"Solid polyethylene ",
"Teflon ",
"Foamed polyethylene produced by gas injection ", #CORRECT ANSWER
"PVC "],


#14. 
[
"To prevent signal reflections ",
"To reduce capacitance ",
"To prevent water ingress ",
"To allow movement of the cable when lashed to the strand "], #CORRECT ANSWER


#15.
[
"At 50 Ohms, the coaxial cable is optimal for RF transmission ",
"75 Ohms is chosen for minimum capacitance ",
"100 Ohms impedance provides best signal quality ",
"At 75 Ohms characteristic impedance, the coaxial cable has minimal attenuation, with adequate breakdown voltage and power carrying capacity "], #CORRECT ANSWER


#16. 
[
"The speed of light in vacuum ",
"The attenuation rate of the cable ",
"The characteristic impedance of the cable ",
"The rate that radio frequency (RF) signals travel through the coaxial cable versus the speed that RF signals travel in a vacuum or free space "], #CORRECT ANSWER


#17. 
[
"1.25 dB ",
"3.5 dB ",
"2 x 2.5 dB, or 5.0 dB ", #CORRECT ANSWER
"4 dB "],


#18. 
[
"1.31 dB ",
"20.0 dB ",
"22.05 dB ", #CORRECT ANSWER
"15.5 dB "],


#19.
[
"Some signal energy is transferred to the load, with the remainder reflected along the coaxial cable back to the source ", #CORRECT ANSWER
"All energy is absorbed by the load ",
"Signals pass through unaffected ",
"Energy is dissipated evenly along the cable "],


#20. 
[
"The difference between transmitted and received power in dBm ",
"The power loss due to cable attenuation ",
"The difference in decibels (dB) between the signal power applied to a terminated cable and the reflected signal power ", #CORRECT ANSWER
"The absolute voltage at the cable input "],


#21. 
[
"Through cracks in the shield where the cable is bent, or tiny holes in the shield ", #CORRECT ANSWER
"From improper grounding of the cable system ",
"Due to water ingress inside the coaxial cable ",
"From nearby high-power RF sources "],

#22. 
[
"Overvoltage on the line can degrade signal quality ",
"Moisture in connectors can block AC signals ",
"Incorrect connector torque can cause signal loss ",
"Over the years, intermittent operation, low-frequency roll-off, and common path distortion (CPD) issues have been attributed to feed-through connectors. "], #CORRECT ANSWER],

#23. 
[
"Twist-on adapters ",
"BNC-to-F adapters ",
"Pin-to-F female adaptors ", #CORRECT ANSWER
"Coax-to-RCA adapters "],

#24. 
[
"Rubber insulating gloves ",
"Cut-resistant gloves ",
"leather work gloves", #CORRECT ANSWER
"Nitrile gloves "],


#25. 
[
"To measure the center conductor length ",
"To inspect the cable for damage ",
"To remove moisture before connector installation ",
"To carefully cut the dielectric away before coring the cable "], #CORRECT ANSWER


#26.
[
"The end of the cable is crushed and deformed, which makes coring the dielectric and sliding connector parts onto the cable difficult. ", #CORRECT ANSWER
"The connector may overheat during operation ",
"The signal will be reflected back at the splice ",
"Loss of grounding may occur at the splice "],


#27. 
[
"Check the cable for continuity ",
"The appropriate length of aluminum shield and dielectric must be removed, to expose the cable center conductor ", #CORRECT ANSWER
"Measure the voltage across the cable ",
"Ensure the cable is properly grounded "],
 

#28. 
[
"Trim the polyethylene jacket carefully ",
"Remove the connector and retry ",
"Clean out any dielectric and aluminum trimmings from the cable and the tool continue coring to the correct depth ", #CORRECT ANSWER
"Apply dielectric paste before coring "],
 

#29. 
[
"QR cable requires no special preparation ",
"Strip the jacket first, then core the aluminum shield ",
"QR cable is first cored and the aluminum shield is stripped before the polyethylene jacket is removed to the proper length, the reverse of other cable types ", #CORRECT ANSWER
"Use a heat gun to soften the jacket before coring "],
 

#30. 
[
"Two coaxial connectors mounted back-to-back ",
"A coaxial barrel connector ",
"A hybrid connector with internal resistors ",
"It is essentially two hardline connectors with a common interface "], #CORRECT ANSWER
 

#31. 
[
"Overlap the cable by one inch ",
"At least two inches after shrinking ", #CORRECT ANSWER
"Shrink exactly to the connector base ",
"Leave the shrink tubing flush with the connector "],
 

#32. 
[
"The inductor shorts the AC source ",
"The magnetic field cancels the AC voltage ",
"The changing polarity AC source current is continually opposed by the inductor cemf current ", #CORRECT ANSWER
"AC passes through the inductor unimpeded "],
 

#33. 
[
"Capacitive reactance ",
"Impedance ",
"Resistance ",
"Inductive reactance "], #CORRECT ANSWER
 

#34. 
[
"Current passes through a short circuit ",
"Voltage is zero across the capacitor ",
"With an AC source, the capacitor continuously charges and discharges for current flow in the same direction, appearing to pass through the capacitor. ", #CORRECT ANSWER
"The capacitor blocks both AC and DC currents "],
 

#35. 
[
"Voltage drops across resistors ",
"Current is stored in the magnetic field ",
"Capacitance is measured in Farads ",
"With energy that is temporarily stored in the electric field "], #CORRECT ANSWER
 

#36.
[
"Impedance is constant regardless of frequency ",
"Reactance is always equal to resistance ",
"Because the capacitive and inductive reactance vary with AC frequency ", #CORRECT ANSWER
"The circuit voltage is independent of frequency "],
 

#37. 
[
"Distance between two peaks in a sine wave ",
"Total resistance in the network ",
"The badwith of frequencies between the 70.7% points of the voltage curve for parallel resonant circuits or the current curve for series resonant circuits ", #CORRECT ANSWER
"Time required for current to stabilize "],
 

#38. 
[
"Bandwidth of the circuit ",
"Inductance of the coil ",
"The Quality factor (Q) ", #CORRECT ANSWER
"Resonant frequency of the circuit "],
 

#39. 
[
"Single resonant circuits ",
"Series resonant circuits only ",
"Multiple resonant circuits ", #CORRECT ANSWER
"Parallel RC circuits only "],
 

#40. 
[
"Group velocity ",
"Signal reflection ",
"Group delay ", #CORRECT ANSWER
"Phase angle "],
 

#41. 
[
"A built-in fuse only ",
"A threaded mounting tap and strand clamp on the back for attachment to the aerial strand or an underground pedestal ", #CORRECT ANSWER
"A water-resistant cap ",
"Direct solder connection to the cable "],
 

#42. 
[
"By twisting the module to unlock it ",
"Using a pry tool to detach the module ",
"Sliding the housing sideways ",
"The seizure screw can be removed, and hardline connector attaches to the side of the housing "], #CORRECT ANSWER
 

#43. 
[
"Mounting brackets and screws ",
"Only the faceplate wiring ",
"The electronic circuitry and male or female faceplate/ housing interconnect pins ", #CORRECT ANSWER
"Exterior shielding only "],
 

#44. 
[
"The more signal tapped off from the input, the greater the insertion loss ", #CORRECT ANSWER
"Insertion loss is independent of tapped signal ",
"Less tapped signal increases insertion loss ",
"Loss occurs only if the cable is damaged "],
 

#45. 
[
"Voltage regulators ",
"Plug in fuses ", #CORRECT ANSWER
"Diode limiters ",
"Inductive coils "],
 

#46. 
[
"Disconnect all output ports ",
"Terminate the common input port ", #CORRECT ANSWER
"Measure the AC current at each port ",
"Swap the input and output connections "],
 

#47. 
[
"Filters AC but blocks RF ",
"Acts as a passive splitter only ",
"Contains a high-pass filter network for downstream only ",
"A power inserter should have minimal impact on the RF in both directions. "],#CORRECT ANSWER
 

#48. 
[
"Blocks all AC from entering the network ",
"Passes DC voltage only ",
"It contains a high-pass filter network that passes RF Radio frequency signals between the two RF/AC ports and blocks the 60-hertz (Hz) AC voltage between the same two ports. ", #CORRECT ANSWER
"Splits RF evenly between all ports "],
 

#49. 
[
"It has a built-in directional amplifier ",
"It has a directional coupler that efficiently routes most of the signal to the output port while removing a small amount of the signal and passing it to the splitter network. ", #CORRECT ANSWER
"Uses a transformer to pass AC only ",
"Contains a fuse that isolates each output port "],
 

#50. 
[
"To isolate RF from the AC source ",
"To prevent signal reflection ",
"To regulate downstream amplifier voltage ",
"To pass AC along to power other amplifiers downstream. "], #CORRECT ANSWER


]

ST2_answers = [
"C", "D", "A", "B", "D", #5
"B", "C", "A", "D", "A", #10
"B", "D", "C", "B", "A", #15
"D", "C", "C", "A", "C", #20
"A", "D", "C", "B", "D", #25
"A", "B", "C", "A", "D", #30
"B", "C", "A", "B", "D", #35
"C", "A", "C", "A", "C", #40
"B", "D", "C", "A", "B", #45
"A", "D", "C", "A", "D", #50
]

###############################ST2 Test##############################################


################################ST3 Test#############################################

ST3_questions  = [
"1. What type of map can be useful for tracking the progress of a network upgrade, or the expanse of a network condition, such as an outage?",

"2. Why are many network design maps drawn on a scale in which 1 inch represents 100 feet, a ratio of 1:1,200?",

"3. When looking at a design map, what do the small circles with an X connected with a solid line represent?",

"4. In a network design map, the squares with the number inside are symbols for what devices?",

"5. Which hardline coaxial cable splicing project would be in the repair and/or maintenance category?",

"6. When studying a network map for an upcoming splicing project, how can you identify the high-output port of an unbalanced 3-way splitter?",

"7. When splicing equipment into underground hardline coaxial cable, if the construction crew forgets to identify the direction of the cable, what can be done to find which cable attaches to the input and output side of the equipment?",

"8. When can a single straight splice connector be used to repair a crack in aerial hardline coaxial cable?",

"9. Why would a technician be asked to measure the signal levels on the highest and lowest downstream channels from a specific location when performing a cost payback analysis?",

"10. What should be used in place of short coaxial cable jumpers to provide a compact and solid mechanical and electrical connection between the equipment housings?",

"11. What is the typical gain of a line extender in dB?",

"12. Line extenders can be powered from the network or from a 120-VAC source. Which of the following statements about line extender power sources is true?",

"13. How much intermodulation distortion degradation is added when two line extender amplifiers with identical distortion characteristics are in cascade?",

"14. What can cause a resistive type of test to deliver false information?",

"15. Why is it unnecessary to measure the unregulated DC voltage on a line extender that has a SMPS?",

"16. As the RF signal travels on the coaxial cable, one portion of the signal may be attenuated more than the others. What term is used to describe a situation where cable attenuation is low, causing signal levels to remain greater at the higher frequencies than at the lower frequencies?",

"17. When setting up the forward amplifier of a line extender, why must the manual gain control be at a mid-range position at the desired operating level?",

"18. Why is it a good practice to measure the downstream input signal and compare the measurements to the calculated levels shown on the network maps before attempting to set up the forward amplifier section of a line extender?",

"19. A return path sweep-and-alignment system is used to adjust which of the following?",

"20. When aligning amplifiers in the return path, what must be achieved and maintained from the customer premises to the headend, or node?",

"21. When opening a distribution amplifier station housing, why is it usually unnecessary to loosen the bolts at the bottom of the housing?",

"22. Shorts in the coaxial cable and excessive amounts of current can damage the distribution amplifier. Several devices can be used to protect the distribution amplifier from these problems. Which device shorts to ground when an overvoltage situation occurs?",

"23. What is the basic amplifier application that increases the amplitude of the radio frequency (RF) signal to compensate for the signal loss of cable and passive devices preceding the amplifier called?",

"24. How does a distribution amplifier in a fiber node receive the downstream radio frequency (RF) signals?",

"25. What is the purpose for distribution amplifiers in a hybrid fiber/coax (HFC) network?",

"26. What does a thermal control circuit in a distribution amplifier do?",

"27. Why is there a diplex filter at each downstream output port in a distribution amplifier?",

"28. What is used to select which distribution amplifier secondary downstream output ports are active and whether they have equal or unequal output levels?",

"29. What characteristics about upstream signals from cable modems and set-top boxes (STB) make them impractical for verifying and aligning a distribution amplifier return section?",

"30. Where does a distribution amplifier module receive the direct current (DC) required for operation?",

"31. What advantage is realized by increasing the voltage in a broadband cable network from 60 VAC to 90 volts?",

"32. How does surge protection at the input and output of a ferroresonant power supply defend against voltage surges?",

"33. Which part of a ferroresonant transformer regulates the load on the secondary winding?",

"34. In a standby network power supply, what comes online to convert the battery voltage to AC, which then goes to the ferroresonant transformer?",

"35. In a power inserter with three filtering networks, what is the purpose of the high-pass filter?",

"36. What inserts AC into the network with a direct connection to an amplifier rather than using a power inserter?",

"37. What is the advantage for supplying AC to multiple amplifiers from one network power supply?",

"38. Where is a clamp-on ammeter attached to measure the output current from a network power supply?",

"39. What is a priority in any standby power supply maintenance program?",

"40. What is the voltage into the second amplifier in cascade, if each amplifier draws 1.5 amps of current, the loop resistance of each section of cable is 1.38 ohms, and the AC source is a 90 VAC network power supply?",

"41. What are the three most common components of an atom and where are they located in the atom?",

"42. At temperatures above absolute zero in silicon, what fills the location of electrons knocked out of their stable orbit by thermal effects?",

"43. Near the junction of the P-type and N-type regions, the free electrons on the N-side move across the junction to the P-side, and the holes on the P-side cross over to the N-side. What prevents any further flow of free electrons and holes?",

"44. In a half-wave power supply, what enables voltage to be provided to despite current flow through the diode stopping?",

"45. What is another name for the bipolar junction transistor (BJT) common collector configuration?",

"46. In which application would a bipolar junction transistor (BJT) common base configuration be used?",

"47. In a silicon bipolar junction transistor (BJT) common emitter amplifier circuit, what should the base voltage be when the amplifier is forward biased?",

"48. What could a light dimmer with a silicon controlled rectifier (SCR) create in a customer premises?",

"49. What are the terminals called in a junction field effect transistor (JFET)?",

"50. What is a consequence of high-speed charging and discharging of the capacitance in a complementary metal oxide semiconductor (CMOS)?",
]

ST3_options= [
#1. 
[
"A network layout diagram ",
"A fiber route map ",
"A network key map ", #CORRECT ANSWER
"A node distribution chart "
],

#2. 
[
"To plan cable routes efficiently ",
"To capture and display the details of the network ", #CORRECT ANSWER
"To determine amplifier gain ",
"To locate damaged cable sections "
],

#3. 
[
"Utility easements ",
"Joint use poles ", #CORRECT ANSWER
"Pedestal markers ",
"Manhole covers "
],

#4. 
[
"Inline amplifiers ",
"Directional couplers ",
"Tap boxes ",
"4-port distribution taps " #CORRECT ANSWER
],

#5. 
[
"Installing a new splice kit on an aerial run ",
"Replacing a damaged splitter ",
"Splicing a short replacement cable with a straight splice connector ", #CORRECT ANSWER
"Adding a new line extender "
],

#6. 
[
"By using a triangle symbol on the map ",
"The high-output port of an unbalanced 3-way splitter is indicated by a dot on the map symbol ", #CORRECT ANSWER
"By checking the cable color code ",
"By measuring the signal at each port "
],

#7. 
[
"Use a tone generator to trace each line ",
"Label each cable with its destination ",
"Check cable IDs on the map ",
"Attach a cable locator to each cable to identify the route that each buried cable follows. " #CORRECT ANSWER
],

#8. 
[
"When the cable is underground and accessible ",
"When the splice is temporary ",
"If the crack is small, water migration is minimal, and the crack is in a straight section of cable ", #CORRECT ANSWER
"When there is a signal loss greater than 3 dB "
],

#9. 
[
"To test the signal strength at each node ",
"To record customer usage patterns ",
"To help the design group determine where to add distribution taps, or tap into the network for a network design ", #CORRECT ANSWER
"To determine the power requirements for line extenders "
],

#10. 
[
"Standard F-connector jumpers ",
"Coaxial barrel adapters ",
"Housing-to-housing adapters ", #CORRECT ANSWER
"Inline splice modules "
],

#11. 
[
"15-20 dB ",
"28-35 dB ", #CORRECT ANSWER
"40-45 dB ",
"10-15 dB "
],

#12. 
[
"Line extenders always require external AC power ",
"Line extenders powered by the network can pass current to other devices ", #CORRECT ANSWER
"Line extenders cannot pass DC voltage to other devices ",
"Line extenders need a separate power supply at each port "
],

#13. 
[
"3 dB ",
"6 dB ", #CORRECT ANSWER
"9 dB ",
"12 dB "
],

#14. 
[
"A cable tear ",
"An impedance mismatch ", #CORRECT ANSWER
"Excessive amplifier gain ",
"Overloaded taps "
],

#15. 
[
"A linear power supply is better for long cables ",
"DC voltage must be measured on all line extenders ",
"SMPS only works at full load ",
"An SMPS provides DC voltage regulation over a wider AC voltage range than a linear power supply. " #CORRECT ANSWER
],

#16. 
[
"Negative tilt ",
"Flat tilt ",
"Zero slope ",
"Positive tilt " #CORRECT ANSWER
],

#17. 
[
"To set the output to maximum ",
"For the automatic/thermal control to work effectively ", #CORRECT ANSWER
"To avoid overloading the line extender ",
"To minimize signal reflections "
],

#18. 
[
"To verify the amplifier type ",
"To adjust the tap settings ",
"Undocumented changes to the network design can affect the designed input to the line extender, or there could be a separate problem that needs to be corrected. ", #CORRECT ANSWER
"To measure downstream frequency response "
],

#19. 
[
"Return path signals only ",
"Signals from a line extender to the headend ", #CORRECT ANSWER
"All upstream cable noise ",
"Only the RF test tones "
],

#20. 
[
"Maximum gain ",
"Unity gain ", #CORRECT ANSWER
"Minimum insertion loss ",
"Equalized output "
],

#21. 
[
"The housing lid is usually attached to the base of the housing with hinges ", #CORRECT ANSWER
"Secured with removable screws on each side ",
"Clipped with spring-loaded latches ",
"Bolted directly to the pedestal "
],

#22. 
[
"A surge protector device ",
"Overcurrent breaker ",
"Voltage limiter ",
"A fast transfer electronic crowbar (FTEC) " #CORRECT ANSWER
],

#23. 
[
"Maximum gain ",
"Unity gain ", #CORRECT ANSWER
"Zero insertion loss ",
"Amplifier bypass mode "
],

#24. 
[
"Through a fiber optic link ",
"Via a coaxial distribution splitter ",
"Through a coaxial cable that is connected to the downstream optical receiver ", #CORRECT ANSWER
"Direct connection to the headend "
],

#25. 
[
"To equalize upstream signals ",
"Boost the downstream signals before being divided and circulated throughout neighbors in the coaxial cable portion of the network ", #CORRECT ANSWER
"To provide backup power to nodes ",
"To isolate each branch from the main trunk "
],

#26. 
[
"Maintaining constant gain at all temperatures ",
"Temperature-compensated voltage regulation ",
"Automatic bias control ",
"It maintains the amplifier output levels as the input levels vary with temperature change " #CORRECT ANSWER
],

#27. 
[
"To prevent AC interference on the output ",
"To separate the downstream radio frequency (RF) from the upstream RF signals ", #CORRECT ANSWER
"To divide the DC bias voltage ",
"To block surge currents from passing upstream "
],

#28. 
[
"Switches or fuses ",
"Plug in modules or jumpers ", #CORRECT ANSWER
"Voltage dividers ",
"Inline coax connectors "
],

#29. 
[
"They are continuous signals that originate from amplifiers ",
"They are of short duration and originate from various locations ", #CORRECT ANSWER
"Signals that propagate only upstream ",
"Repeating pulses from taps "
],

#30. 
[
"Directly from the AC network ",
"From a DC power supply module that converts the AC voltage to DC voltage ", #CORRECT ANSWER
"Through a line extender ",
"From a battery backup only "
],

#31. 
[
"Voltage is doubled for more efficient operation ",
"Current is reduced to prevent overload ",
" ",
"Operating with 50% more voltage reduces the voltage drop and current drawn in the network for more efficient power utilization " #CORRECT ANSWER
],

#32. 
[
"By grounding the network lines directly ",
"By passing voltage surges (within the surge device rating) to ground without damage ", #CORRECT ANSWER
"By converting AC surges to DC ",
"By installing series resistors "
],

#33. 
[
"The magnetic shunt ", #CORRECT ANSWER
"Core regulator ",
"Flux compensator ",
"Load stabilizer "
],

#34. 
[
"The inverter module in standby mode ",
"The battery-powered inverter ", #CORRECT ANSWER
"A DC-to-DC converter ",
"The AC bypass transformer "
],

#35. 
[
"A low-pass filter network ",
"An isolating transformer ",
"A notch filter ",
"To prevent the 60 Hz AC from passing between the two RF/AC ports " #CORRECT ANSWER
],

#36. 
[
"Voltage injection through the coax ",
"The amplifier AC circuitry ", #CORRECT ANSWER
"Capacitor coupling only ",
"External power distribution "
],

#37. 
[
"Reduces the number of required taps ",
"Extends the RF coverage ",
"Protects the network from lightning ",
"Allows the designer to place amplifiers without concern about access to electrical utility power " #CORRECT ANSWER
],

#38. 
[
"Wrapped around the coax shield and tightened ",
"Clamped around the conductor attached to the lug that tightens down on the coaxial cable connector pins ", #CORRECT ANSWER
"Inserted in a measuring port ",
"Attached to the amplifier housing "
],

#39. 
[
"Battery replacement schedule ",
"Annual load testing ",
"Battery Care ", #CORRECT ANSWER
"Transformer inspection "
],

#40. 
[
"90.00 VAC ",
"83.79 VAC ", #CORRECT ANSWER
"87.50 VAC ",
"80.00 VAC "
],


#41. 
[
"Protons and neutrons are located in the nucleus of the atom and electrons are located in orbit around the nucleus ", #CORRECT ANSWER
"Electrons and protons are scattered evenly throughout the atom ",
"All subatomic particles are located in the nucleus ",
"Neutrons orbit the nucleus while electrons remain stationary "
],

#42. 
[
"An electron deficiency on the P-type side ",
"A positive charge called a hole ", #CORRECT ANSWER
"An extra electron in the conduction band ",
"A neutral charge particle "
],

#43. 
[
"PN junction barrier ",
"The parameters are self evaluated ",
"The depletion region ", #CORRECT ANSWER
"Electron flow layer "
],

#44. 
[
"The diode forward drop ",
"The capacitor across the load ", #CORRECT ANSWER
"The transistor base-emitter voltage ",
"The inductor series voltage "
],

#45. 
[
"Common emitter amplifier ",
"Common base amplifier ",
"Common collector amplifier ",
"Emitter follower " #CORRECT ANSWER
],

#46. 
[
"To amplify high-frequency signals ",
"For impedance isolation between a low-impedance device and high impedance amplifier ", #CORRECT ANSWER
"To convert AC to DC ",
"To regulate current flow in the circuit "
],

#47. 
[
"Base is 0.3 volts above emitter ",
"Base voltage equals collector voltage ",
"Base is 1.2 volts above emitter ",
"0.7 volt above or below the emitter voltage, depending on whether it is an NPN or PNP transistor. "#CORRECT ANSWER
],

#48. 
[
"Electromagnetic interference (EMI) ",
"Radio frequency interface (RFI) ", #CORRECT ANSWER
"Pulse-width modulation interference (PWM) ",
"Capacitive coupling effect "
],

#49. 
[
"Anode, cathode, and gate ",
"Collector, base, and emitter ",
"Gate, source, and drain ", #CORRECT ANSWER
"Input, output, and control "
],

#50. 
[
"Excessive power consumption ",
"Short circuiting of gates ",
"Overheating of the CMOS chip ",
"A slowdown in the CMOS circuit capability to process data " #CORRECT ANSWER
]

]

ST3_answers = [
"C", "B", "A", "D", "C", #5
"A", "D", "C", "A", "C", #10
"C", "B", "B", "A", "D", #15
"D", "A", "C", "B", "C", #20
"A", "D", "A", "C", "B", #25
"D", "A", "B", "A", "B", #30
"D", "A", "A", "D", "D", #35
"B", "D", "A", "C", "A", #40
"A", "B", "C", "A", "D", #45
"A", "D", "A", "B", "D", #50


]

#####################################ST3 test##############################################


####################################ST4 Test##############################################

ST4_questions  = [
"1. What does allowing current to flow in only one direction enable the diode to do?",

"2. Which statement about a forward-biased silicon diode is true?",

"3. What are two uses of positive, intrinsic, negative (PIN) diodes?",

"4. What is a desirable feature of Schottky barrier diodes?",

"5. Which type of diode utilizes the junction capacitance across a reverse-biased diode?",

"6. What limits the number of colors from light emitting diodes (LED)?",

"7. For an application where it is undesirable to have electrical conduction (continuity) between an input and an output, what component would be used?",

"8. What must be added to a light emitting diode (LED) to make it a Fabry-Perot (F-P) laser?",

"9. What is the purpose of a back-facet diode in an optical transmitter?",

"10. Which type of rectifier circuit uses two alternating current (AC) waveforms on the transformer secondary?",

"11. What is a metallic time domain reflectometer (MTDR)?",

"12. How does a time domain reflectometer (TDR) measure the distance to a reflection from a fault or the end of a cable?",

"13. Velocity of propagation (VOP) is the speed of the radio frequency (RF) signals traveling in a coaxial cable relative to the speed of light. What is the range of VOP factors for broadband coaxial cable?",

"14. What presents the biggest electrical shock hazard when operating a time domain reflectometer (TDR) in the network?",

"15. What does the decibel return loss (dBRL) displayed on most time domain reflectometers (TDR) indicate?",

"16. Anomalies, such as echoes and blind spots, can hide cable faults or cause a technician to misinterpret the signature of a time domain reflectometer (TDR) waveform. What causes an echo on a waveform TDR?",

"17. What type of adapter provides a clean transition from the hardline coaxial cable to an F-connector when testing hardline coaxial cable with a time domain reflectometer (TDR)?",

"18. How is a time domain reflectometer (TDR) used during a tap audit or when investigating a suspicious network connection?",

"19. When using a cable locator, why is it unnecessary to disconnect the cable from any connections?",

"20. What should be done before measuring any distance with a measuring wheel?",

"21. Which of the following problem(s) are caused by egress from a HFC network?",

"22. What leakage level must be entered in the leakage log?",

"23. Which is a benefit of an aggressive signal leakage policy?",

"24. What is done for leak measuring 1.25 μV/m (microvolts per meter) from about 160 feet away from the coaxial cable network?",

"25. If the leakage detector indicates there is a leak and displays a reading of 14 μV/m per meter measured at 80 feet from a possible leak source, what is the approximate calculated level of the leak from 10 feet?",

"26. When using the triangulation technique to find the source of a leak, why is a dipole antenna used?",

"27. When trying to find the source of a very strong leakage signal, what should be done?",

"28. When troubleshooting signal leakage in the drop system, what does it mean if all signs of signal leakage disappear when the ground block is disconnected and terminated on the side connected to the customer premises?",

"29. According to the FCC leakage regulations, what distance must an antenna be from the network for leakage level measurements? The antenna must be 3 meters (10 feet) from the network elements and 3 meters (10 feet) above the ground.",

"30. When calculating the network CLI, what is done with leaks that are equal to or greater than 50 μV/m per meter measured 10 feet from the network?",





]

ST4_options = [
#1. 
[
"Convert DC to AC ",
"Change AC to DC (rectification) ", #CORRECT ANSWER
"Amplify the signal ",
"Block AC signals "
],

#2.
[
"The diode has zero resistance in both directions ",
"It only conducts at high frequency ",
"The voltage drop across the diode is approximately 0.7 volt. ", #CORRECT ANSWER
"Diodes invert the polarity of the signal "
],

#3. 
[
"Used as power regulators ",
"Used to block DC in circuits ",
"Used as high-voltage rectifiers ",
"As variable radio frequency (RF) resistors and fast RF switches. " #CORRECT ANSWER
],

#4. 
[
"Schottky diodes are slower than regular silicon diodes ",
"They have a lower voltage drop than silicon diodes ", #CORRECT ANSWER
"Silicon diodes have a smaller junction capacitance ",
"They can handle higher currents than silicon diodes "
],

#5. 
[
"A Zener diode ",
"A varactor diode ", #CORRECT ANSWER
"A light-emitting diode (LED) ",
"A PIN diode "
],

#6. 
[
"The semiconductor substrate type ",
"The elements that can be used for LED dopants and their energy levels ", #CORRECT ANSWER
"The diode forward voltage drop ",
"The LED physical package type "
],

#7. 
[
"A transformer isolator ",
"An opto-coupler ",
"An AC-to-DC converter ",
"An opto-isolator " #CORRECT ANSWER
],

#8. 
[
"A Fabry-Perot cavity with two parallel mirrors ",
"An interferometer, consisting of a mirror on one side of the laser diode and a partially-reflecting mirror on the other side ", #CORRECT ANSWER
"A grating on the LED surface ",
"A PIN junction laser diode "
],

#9. 
[
"To measure current through the diode ",
"To sense the light level being put out by the diode ", #CORRECT ANSWER
"To reflect light back into the diode ",
"To regulate temperature of the diode "
],

#10. 
[
"A half-wave rectifier ",
"A bridge rectifier ",
"A full-wave rectifier with a center-tapped transformer secondary. ", #CORRECT ANSWER
"A capacitor filter "
],

#11. 
[
"A signal generator ",
"A voltmeter ",
"A test instrument that measures reflected voltage at discrete moments in time to evaluate the electrical characteristics of metallic cables. ", #CORRECT ANSWER
"An oscilloscope "
],

#12.
[
"By measuring the voltage across the cable ",
"By counting pulses manually along the cable ",
"Circuitry within the TDR converts the pulse travel time into distance and displays the information as a waveform with a scale showing the distance to the reflection. ", #CORRECT ANSWER
"By using a built-in meter to measure cable length "
],

#13. 
[
"0.5 to 0.7 ",
"0.78 to 0.93 ", #CORRECT ANSWER
"1.0 to 1.2 ",
"0.95 to 1.05 "
],

#14. 
[
"The high-frequency RF signal ",
"The low-frequency AC voltage on the coaxial cable ", #CORRECT ANSWER
"Electrostatic discharge from the cable ",
"DC bias voltage from the amplifier "
],

#15. 
[
"Signal-to-noise ratio ",
"The relative severity of a cable fault ", #CORRECT ANSWER
"The cable length ",
"The cable insulation rating "
],


#16.
[
"The extra distance the TDR pulse travels after initially reflecting off the end of the cable span ", #CORRECT ANSWER
"The initial pulse travel time of the cable ",
"The velocity of propagation error in the TDR ",
"The pulse reflection caused by the cable shield "
],

#17. 
[
"The hardline cable-to-F female adapter (BAFF) ", #CORRECT ANSWER
"A standard F-to-F barrel connector ",
"A TDR waveform adapter ",
"A coaxial grounding block "
],

#18. 
[
"Verify cable continuity ",
"Identify signal loss ",
"To confirm an illegal connection of customer premises equipment based on the signature of the TDR waveform ", #CORRECT ANSWER
"Measure AC voltage on the cable "
],

#19. 
[
"Disconnect all other cables ",
"Use a high-frequency signal generator ",
"Ground the cable before testing ",
"Because the locating signal is carried on the cable shield "#CORRECT ANSWER
],

#20. 
[
"Set the measuring wheel distance counter to zero ", #CORRECT ANSWER
"Mark the start point with a chalk line ",
"Calibrate the measuring wheel with a tape measure ",
"Ensure the wheel is clean of debris "
],

#21. 
[
"Unauthorized broadcasting of RF signals ",
"Interference with aeronautical navigation and communication, amateur radio, public service, and cellular communications. ", #CORRECT ANSWER
"Overloading the coaxial network ",
"Creating video signal distortion for customers "
],

#22.
[
"Any signal above 10 μV/m ",
"Leaks 20 μV/m (microvolts per meter) or higher measured 10 feet from the cable. ", #CORRECT ANSWER
"A signal below 5 μV/m ",
"A maximum of 50 μV/m "
],

#23.
[
"Decreased ingress-related service calls ", #CORRECT ANSWER
"Lower customer complaints about billing ",
"Improved amplifier efficiency ",
"Reduced cable corrosion issues "
],

#24. 
[
"Repair all leaks immediately regardless of level ",
"Inspect the cable visually for damage ",
"Measure leakage at 160 feet and log it ",
"The leak level is likely 20 μV/m or higher when measured 10 feet from the cable and must be fixed and recorded in the leakage log. " #CORRECT ANSWER
],

#25
[
"112 μV/m ", #CORRECT ANSWER
"100 μV/m ",
"120 μV/m ",
"90 μV/m "
],

#26. 
[
"The antenna can pick up multiple directions of signal ",
"The dipole antenna is directional and picks up the strongest signal that is at a right angle, or perpendicular to the antenna elements. ", #CORRECT ANSWER
"The antenna amplifies the signal automatically ",
"The antenna measures the voltage of the cable "
],

#27.
[
"Reduce the distance from the source ",
"Increase the antenna gain ",
"Rotate the antenna horizontally ",
"Reduce the sensitivity of the leakage detector or even remove the antenna and allow the connector alone to pick up the leakage signal. " #CORRECT ANSWER
],

#28. 
[
"The ground block is faulty ",
"The customer equipment is overloaded ",
"Something inside the customer premises is the leakage source ", #CORRECT ANSWER
"A break in the network main line "
],

#29.
[
"Measure at eye level ",
"Use a 1-meter distance from the cable ",
"Keep the antenna on the ground ",
"The antenna must be 3 meters (10 feet) from the network elements and 3 meters (10 feet) above the ground. " #CORRECT ANSWER
],

#30.
[
"Add all leakage readings directly ",
"The leakage values are squared and then added together, then multiplied times a factor based on how much of the network was tested in 90 days. ", #CORRECT ANSWER
"Multiply all readings by 2 ",
"Average all readings without squaring "
]

]

ST4_answers = [
"B", "C", "D", "C", "B", #5
"A", "D", "C", "B", "C", #10
"C", "C", "A", "C", "B", #15
"A", "A", "C", "D", "A", #20
"B", "C", "A", "D", "A", #25
"B", "D", "B", "D", "B", #30


]

#####################################ST4 test##############################################




# ----------------------------------------------------------------#
_technician_conventional = ["A.",
                         "B.",
                         "C.",
                         "D."],  # List of options for fiber
#------------------------------------------------------------------#
installer_technician_conventional_questions = ["How old are you?"]
#------------------------------------------------------------------#
installer_technician_conventional_answers = ["a"]
#------------------------------------------------------------------#

###############email generator#####################
class EmailGenerator:
    def __init__(self):
        # emails below
        self.emails = {
            "3000452": "example@gmail.com",
            "353": "example1@gmail.com",
            # emails above
        }

    def get_email(self, number):
        number_str = str(number)

        # Retrieve the email address based on the number
        return self.emails.get(number_str, "No email found for this number.")


###################  region generator  ##################

class StateInfo:
    def __init__(self):
        self.state_info = {
          #Highsplit

          "standard":"HS_STANDARD- used for all new taps, and existing taps that are still working at standard drop levels and within 150’ from the tap. Standard drops will require the tap to be within optimal signal ranges.",


  

    def get_state_info(self, state_name):
        state_name = state_name.lower()
        return self.state_info.get(state_name, "State information not found.")



class RegionGenerator:
    def __init__(self):
        self.regions = {
            "Georgia": "CHFIBER",  # GEORGIA
            "georgia": "CHFIBER",
           

            # Add more regions as needed
        }

    def get_region(self, region_name):
      return self.regions.get(region_name.lower(), "Region not found.")


class TestBot:
    def take_test(self, questions, options, correct_answers):
        total_questions = len(questions)
        correct_guesses = 0
        guesses = []

        print("\n--- Start Test ---")

        for i in range(total_questions):
            print(f"\nQuestion {i + 1}: {questions[i]}")
            for j in range(len(options[i])):
                print(f"{chr(65 + j)}. {options[i][j]}")

            guess = input("Enter (A, B, C, D): ").upper()
            guesses.append(guess)

            if i < len(correct_answers) and guess == correct_answers[i].upper():
                print("CORRECT CHOICE")
                correct_guesses += 1
            else:
                print("Wrong choice")

        print("\n--- End Test ---")

        self.display_score(correct_guesses, total_questions, guesses)

    def display_score(self, correct_guesses, total_questions, guesses):
        print("\n-------------------------------------------")
        print("RESULTS")
        print("-------------------------------------------")

        print("Answers:")
        for i in range(total_questions):
            print(f"{i + 1}. {guesses[i]}")

        score = (correct_guesses / total_questions) * 100
        print(f"\nYour score is: {score:.2f}%")


#Report issue function
def report_issue():
    issue = input("Please describe the issue: ")
    with open("issues.csv", mode="a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([issue])
    print("Issue reported successfully.")


#Main Function
def main():
  print("Hello, I am here to assist you!")
  test_bot = TestBot()
  email_generator = EmailGenerator()
  region_generator = RegionGenerator()
  state_information = StateInfo()
  geolocator = Geolocation()


  while True:
      user_input = input("Enter your command: ").lower()

      if user_input == "take st1 test":
            test_bot.take_test(ST1_questions, ST1_options, ST1_answers)
      elif user_input == "take st2 test":
            test_bot.take_test(ST2_questions, ST2_options, ST2_answers)
      elif user_input == "take st3 test":
            test_bot.take_test(ST3_questions, ST3_options, ST3_answers)   

      elif user_input == "get email":
          number = int(input("Enter the number for the email you want to get: "))
          email = email_generator.get_email(number)
          print("Email:", email)

      elif user_input in ["state info", "get state info", "state information", "info on this state"]:
          state_name = input(
              "Enter a state name + what you want info on '[Cables, Coax equipment, power supply Naming standards or WiFi Designs]':   ")
          state_info = state_information.get_state_info(state_name)
          print(state_info)

      elif user_input == "get region":
          region_name = input("Enter a region name: ")
          region = region_generator.get_region(region_name)
          print("Region:", region)
      elif user_input == "report":
          print("State the issue clearly, then add the date and time!")
          report_issue()
      elif user_input == "print address":  # Add geolocation as an option
          location_name = input("Enter an address: ")
          try:
              location = geolocator.get_location_details(location_name)
              if location is not None:
                  print("Address:", location.address)
                  print(location.latitude)
                  print(location.longitude)
              else:
                  print("Location not found.")
          except Exception as e:
              print("An error occurred:", str(e))

      elif user_input == "exit":
          print("Goodbye")
          break

      else:
          print("Invalid command. Please try again.")

if __name__ == "__main__":
  main()
