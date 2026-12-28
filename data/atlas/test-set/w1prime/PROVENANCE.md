# Provenance of the working files not stored here

These files stay outside the public repository: the messages and source extracts contain
copyrighted text, and the pasted replies are the working transcripts from which the records were
made. Their SHA-256 hashes, computed 2026-12-27, let anyone who holds them check them against
these records. File names are the working names used in the session logs.

Notes:
- **Messages:** the exact text built for each pair and pasted into both encoders. In P8 and G1
  claude.ai then removed invisible characters from Claude's copy (Amendment 1, item 5), so the
  Claude encoder did not receive these exact bytes.
- **Replies as pasted:** the encoder's whole reply as Gary pasted it, transcribed; the records
  were filled in from these. `G4.chatgpt.reply_as_pasted.txt` is the counting first run,
  `G4.chatgpt.rerun.reply_as_pasted.txt` the rerun.
- **G4 edition:** the Open Logic text came from Gary's build at revision `8d13b50`; the message
  named `2e19d09`, whose section source file is the same git blob (Amendment 1, item 4).
- **Not used in any message:** `G2_source_extract_clp2_2022-08-23_edition.txt` (an earlier
  CLP-2 edition, replaced by the 2024 edition that INVENTORY names before G2 was run) and
  `P2_candidate_grant_translation_as_received.pdf` (an English translation; P2 used the German
  original). They are listed so that the working folder is fully accounted for.

```
88087e9652553c86850eaeb9a29a7caa4fde5d813e970695680c6930b15b4182  messages/G1_message.txt
abf3f53f7495a9ed36e7042e1b1ba3937eb61d6b59bad1dbd94523a0cb1485c3  messages/G2_message.txt
eea63da441599a9f7455e28fbb6ef8492e59aa3d494c2dedfe2087480397f29c  messages/G3_message.txt
8350a9134055f9bf34362d9795bbc6e04385b881db32133792511574b82eb36a  messages/G4_message.txt
0f6abd010450886634115bd146f28f7b1165137c1bf38559cf75df58174911cb  messages/P2_message.txt
5a87fbc403498aca6acbefca4a17a86a27e060857ef1e22580e92b4b449d6e1a  messages/P8_message.txt
d99614dda59280e4b09fdf8befb0137f8f3ac931f857b760c846f316c66f1fac  messages/P9_message.txt
bcb2f96765bd8c4744cc280207b1d5be6bdf19493856e837359058c53c63283e  messages/G1_source_axler_6.76.txt
ccd393b33cfafae1d39a0c3585272bca90a68bedd214d3ac8b9679133c25764f  messages/G2_source_clp2_2024-08-16_lines35283-35422.txt
314a1e93a14dbb68426520fe147fb203a5844ca07af68c6b20bcc03acfeb8da7  messages/G2_source_extract_clp2_2022-08-23_edition.txt
486f27a6c916e9d16403f8c5c293a4e5135eb0d151221678c6513377ba3ba6db  messages/G3_source_smith_2020_thm34.4.txt
bd303cc773a92d9da5f143f25668db87f113e3e93d7b9593884d2b85fde9a20a  messages/G4_source_openlogic_8d13b50_sec41.12.txt
e08b451b4f01b94ad18b88f818e76d1ebf6060b9dcbfeabb27d373e357f879ac  messages/P2_source_cantor_1874_s2.txt
a11ffd25447d683f37683719c8e0785656490e794d0b8b9b1385baa42b2ae9aa  messages/P8_source_axler_2.17.txt
fc0d86467b2f18700ccc1374607b301cfcff50872e49ed23a9ee4d0fc26ecab2  messages/P9_source_smith_2020_thm24.4_main_proof.txt
c71ef39b4c96c3b9dae600ec720378a90219f5a46777b38c879b72e4fe191d7d  raw/G1.chatgpt.reply_as_pasted.txt
fb919be27bcefcfd24a77ae123be4ad605f11a8bdfa7c12b8dc71709671b68ca  raw/G1.claude.reply_as_pasted.txt
62c8625f986692bf30ead5f7c5c899df4fcdfff6e2f9cf367d8ae8b69fc24f01  raw/G2.chatgpt.reply_as_pasted.txt
8fdc12dc1b7578be1da9bf5dff8c8307f07f18fdbb0fd1d68d9e9cfe7c4014f8  raw/G2.claude.reply_as_pasted.txt
deba16886eddc515fd0af4f5442ca6d357e6f18fd4c02a2aa5c853200207cdc9  raw/G3.chatgpt.reply_as_pasted.txt
715a9f4d2cdbec940788bd663235228a815e7e2dcf0ccf7d7b80872c19c65cc5  raw/G3.claude.reply_as_pasted.txt
0579f21246a65c15d83a44ab087bf6e9e3e651445fc1bdae0700bda377131228  raw/G4.chatgpt.reply_as_pasted.txt
5c11f0487e25dc9603a9bca0d90895780de904eee43496c6d75ed9ef3c8be426  raw/G4.chatgpt.rerun.reply_as_pasted.txt
4c266fc97d2e234904bf5a3cebde2646c34278cbcef0177aeb5f091b4e596fc6  raw/G4.claude.reply_as_pasted.txt
6881e11444efa7b7d97021aa7e01c6570cd6a26d39e2ea909b27c29ec47c675e  raw/P2.chatgpt.reply_as_pasted.txt
2abdb2cf7d91e9ce59583f6271cdc5dac262ccb7330aa3f5ccc62e2ec305f7c0  raw/P2.claude.reply_as_pasted.txt
22f3fb4b790de69493828bf067c88c0b554da78779610113763c08d256258998  raw/P8.chatgpt.personalized.EXCLUDED.reply_as_pasted.txt
65896677f46e350232d5a3a428b1f808159bf412bf7212f305d65c7839d50103  raw/P8.chatgpt.reply_as_pasted.txt
b4ed8081f17dcf8bf3237afae3bbb92f82aff38878907d6593f5975016a5b275  raw/P8.claude.reply_as_pasted.txt
171a20aa99ff388b495c8f324222f98aa0f718985b74200f568f3d7bd94439b3  raw/P9.chatgpt.reply_as_pasted.txt
c7a1a07f8a0865474308eefce6ac91ba8fb778c121f86dddd23a55ee9c9a64b9  raw/P9.claude.reply_as_pasted.txt
5787f8e0d9a587fa35a89c8a11a5d5f6952379b1862ac960c06add463255df94  messages/GodelBookLM_2020-08_as_received.txt
365d7b538ea691d4c57b8c020e42c0eda74de55bc89ed6ce5c0a01139f1e895a  messages/MIRA_as_received.txt
7c5324bf3e218ab940bc36b5382eadd424584cdf63c1d10d5d8cba1b3fe760cc  messages/P2_candidate_grant_translation_as_received.pdf
c0e60fa0d931d52a31e0c0f18b98f64003260b0ad944e7ef1641b2bd4fc32bba  messages/P2_cantor_1874_german_as_received.pdf
055ff305add42d52341dd85b6ad853c385e29ef3c31aa2b8dcec7505ee1f2013  messages/clp_2_ic_text_2024-08-16_as_received.txt
a63a5f17e3cbfd79d88aaa14caf0374852c6d96a9501cab78076ad21c41807d9  messages/open-logic-complete_26.12_8d13b50_as_received.pdf
```

## The eight non-counting cases (2026-12-28, Amendment 2)

These runs used the command-line tools (Amendment 2), so the encoders' raw output is stored in
`raw-cli/` exactly as the tools wrote it, and is not listed here. What stays outside is the
messages (five of the eight hold copyrighted excerpts; the three Cantor ones are public domain), the excerpts themselves, and the sources
as received. The three Cantor excerpts (P6, P7a, P1; public domain) are also stored in
`sources/`, and their hashes here match those copies.

Notes:
- **Messages:** each was built once with the same packet blob (`caec2149…`) and handed to both
  tools from the file, by shell redirection, so both encoders received these exact bytes. The
  copy on Gary's PC was checked against these hashes for every case before the runs, and Gary
  attached the copy beside each pair's output; every attached copy matches.
- **Cantor 1891 page images:** close-ups from the Göttingen digitized scan (Jahresbericht der
  DMV 1, PURL `PPN37721857X_0001`), from which the P7a and P1 excerpts were transcribed.
- **P5 and P7b sources:** Gary's app converted the PDFs to text on upload; the excerpts were
  checked against the PDFs read in a browser, and for P5 a page view and a close-up were saved.

```
feace41e5acf5afac421fd262fee894582ade178cba38b39f2f33d19215d067c  messages/P6_message.txt
f44148db01325f577b99e6ac44fe86c2deba519ced586178df4300d896a6293f  messages/P4_message.txt
a7c036c908cb8358b57cb555fab06200ed27ec28347572966c49dff96f3eee7b  messages/P7b_message.txt
7fb6a703b2a833e9c39fca26c3ec3b0aa88f5537256d4c49cb1637e347a2a304  messages/P10_message.txt
87473f6007d3d68345fa0a9f80f0a131bc4ba68b4274a9b2ebbaf755c12c2409  messages/P7a_message.txt
f4a68cbb1f3b5cbd40649b3cf938053660aaa48be549ac4ce27e78b6797be3ca  messages/P1_message.txt
5a7661c4fbdc2f758438289b77a2306cd7df409703c83520192a58cc7967cab2  messages/P5_message.txt
38a2707457c57a3be4f06ae5dc0425d5ca451d5dbaffa3f498d424ed840f23a8  messages/P11_message.txt
0f14022b81a8b7b6ee27de1e374ee07c3e794ebf3997eb076b6620b50e9524ee  messages/P4_source_karagila_thm3.2.txt
f3887e19ea9bea7f64b4577dc5bb8af61f38cf99791b689fd4d6238625979660  messages/P7b_source_plp_thm12.3.1_cor12.3.3.txt
772f2982e4facbb6270ab6c44a87058172430a1f27a8ce14e7437117fb44d371  messages/P10_source_lawvere_1969_thm1.1.txt
6d110c7dbf5d13d2127f2586788e0fc4180a2767806578d04dcf761a6ec7c7ce  messages/P5_source_hammack_thm14.4.txt
72d82979bd89da4df8c9a45f8c05fd49d2ced314623ba96034fa645f1215fbf8  messages/P11_source_tourlakis_thm1.1.1.txt
74f5b3f3d5b25537f180e9e03d67f182b067b9f7ab5e87f2d986df2dfd9eea60  messages/P6_source_cantor_1874_s1.txt
3e7a3a3b8ac0c37a02181b04ee774ff9f3ee223d6c701e9756b086cc8f29eec6  messages/P7a_source_cantor_1891_p75-76.txt
4d8170edb6ce4662f8397d5083753568d02a0fd6f7c9ae0b75748dc25837bcb7  messages/P1_source_cantor_1891_p76-77.txt
5907564aba34aea99b38aa8afd617f9c8a82262f8dae6aa76dbfeeeb2b4d22c8  messages/P4_karagila_forcing_2026-08-24_as_received.pdf
e02c0511374a32e6dd89a4e2370b6224ccece15c8dc98af66b8e7ed7dcb55b84  messages/P7b_plp_2026-01-26_text_conversion_as_received.txt
65ae0958cb0f6350da05499f9d772732111338315c794fcb8aae37052b5f3897  messages/P10_lawvere_tac_reprint15_as_received.pdf
d9ea8388192a06b1658190c194a6f3f9372a9b9d1b49275ef8f8f4c405b89659  messages/P5_hammack_bookofproof_3.4_text_conversion_as_received.txt
a20f6b67767450edc071b77cf9fedcbf9c4a66061d35bf56845f34c4413229b8  messages/P5_hammack_p277_view.jpg
9a78646d092481a354203b5cf4a6364f414b1b559edbae50f40867980aa78bce  messages/P5_hammack_p277_array_closeup.png
59396695c2af95ecee7e65881896050db387d826d092807632273f2c0d0f76de  messages/P11_tourlakis_recursion-thm_2018_as_received.pdf
343e69c517c4935d9b7d984ba4f41e09c57bdfe3b62067dd9e956f984b920aa6  messages/cantor1891_scan_closeups/p75_lower.png
16290e8275240e312c80fd0dd65aa9001227d2b98c7ab012b6d47796727f952b  messages/cantor1891_scan_closeups/p76_lower.png
d6ecca5116bd72b9e9bb0ec18b662fd272284e791bfb36b1116dac88989cdb0c  messages/cantor1891_scan_closeups/p76_upper.png
b4b865a61248935eab863cd10f0e39331be7abfa62cb01580e3614c120d5badd  messages/cantor1891_scan_closeups/p77_lower.png
e746b7dc25246771634716b10e226b43debabca726499f5ba1dd72460293ce70  messages/cantor1891_scan_closeups/p77_upper.png
4c45357d2520e207f841781a7f05edf33823b7330353014137ebefb7db5058c8  messages/cantor1891_scan_closeups/p78.png
```
