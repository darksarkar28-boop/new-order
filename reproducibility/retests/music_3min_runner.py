#!/usr/bin/env python3
"""Six original three-minute song targets in Kaggle interactive T4. No external music,
no API credentials, and no model substitution. CPU-only --validate-only is safe.
Run --family ace_xl then flash then yue2, or --family all sequentially."""
import argparse, array, base64, contextlib, gc, hashlib, io, json, math, os
from pathlib import Path
import re, shutil, socket, subprocess, sys, tarfile, threading, time, urllib.request, wave, zipfile

DATA=json.loads(r'''{
  "assets": {
    "audio-v0.9.9-bin-ubuntu-x64-cuda12.8-colab.tar.gz": {
      "url": "https://github.com/0xShug0/audio.cpp/releases/download/v0.9.9/audio-v0.9.9-bin-ubuntu-x64-cuda12.8-colab.tar.gz",
      "bytes": 238870287,
      "sha256": "75d16b23bbfa6deca87ce5c9ca3933cf97831f0bbd7b6ea8738feb8b5e078312"
    },
    "audio-v0.9.9-cudart-ubuntu-x64-cuda12.8.tar.gz": {
      "url": "https://github.com/0xShug0/audio.cpp/releases/download/v0.9.9/audio-v0.9.9-cudart-ubuntu-x64-cuda12.8.tar.gz",
      "bytes": 787024834,
      "sha256": "b46bc4a875e74e773a216946a80b57f81c669a7181ec65975aae1d5671cbef41"
    }
  },
  "manifest": {
    "flash": {
      "repo": "audio-cpp/ACE-Music-V1-Flash-GGUF",
      "revision": "61ee69f3f79198fad2618a53cb94059f6c5697f7",
      "family": "ace_music",
      "precision": "Q8_0",
      "files": [
        {
          "path": "ace-music-v1-flash-q8_0.gguf",
          "bytes": 6772988896,
          "sha256": "3b4269826d5229b4a7dfa0dabc31fed0a88217a99372372e7e0062f343fba2c6",
          "git_blob": "6854c65e2b201e5c0aea4056bde6c7ff3212d64f"
        }
      ],
      "session_options": {
        "ace_music.mem_saver_level": 2
      }
    },
    "yue2": {
      "repo": "audio-cpp/Yue2-3B-GGUF",
      "revision": "d4cc8d8747278ddc5fc702d54ceb577c6a36e0cb",
      "family": "yue2",
      "precision": "Q8_0 main + F16 VAE",
      "files": [
        {
          "path": "yue2-3b-q8_0.gguf",
          "bytes": 4264195616,
          "sha256": "52be345b5155bf9ef0b2411e7df8d1d2b8e13b6d977a2f70c35612ec69b1f591",
          "git_blob": "5478a97fed2ce17b1b3e95613ab18581c931187e"
        },
        {
          "path": "yue2-vae-f16.gguf",
          "bytes": 265218656,
          "sha256": "d4f4a05d8f291ae820cd1e43609da3fa91b56465810091a2b08c3350b751719d",
          "git_blob": "f249489ddcff7b3885218713ccbe7246a9b66d23"
        },
        {
          "path": "sidecars/yue2-generation-config.json",
          "bytes": 466,
          "sha256": "203830cebde6e3644eb291925362990d198e66c3b6006cd11f1aaa21904bcc61",
          "git_blob": "f8214009f5bb5425319e4519b12e4853ad72acf3"
        },
        {
          "path": "sidecars/yue2-model-config.json",
          "bytes": 959,
          "sha256": "ad3477bbef890bf98ae196c1e4b44779494a6231c4ab66f32708eabadf265329",
          "git_blob": "9584e50ba9d6e487690544e14dd7555edbe27973"
        },
        {
          "path": "sidecars/yue2-qwen.tiktoken",
          "bytes": 2561218,
          "sha256": "b2b1b8dfb5cc5f024bafc373121c6aba3f66f9a5a0269e243470a1de16a33186",
          "git_blob": "9b9b0e0416d84d7c88333eb261c77e5fe2d7f7be"
        },
        {
          "path": "sidecars/yue2-vae-config.json",
          "bytes": 1378,
          "sha256": "f0191bb9694009956de44e0c361a6f1334760be4c8f848e599bde242a54a0970",
          "git_blob": "f68832bef1b99f53dd70460f6b0d336971a664b8"
        }
      ],
      "session_options": {
        "yue2.model_gguf": "yue2-3b-q8_0.gguf",
        "yue2.vae_gguf": "yue2-vae-f16.gguf",
        "yue2.mem_saver": true,
        "yue2.attention": "auto"
      }
    },
    "ace_xl": {
      "repo": "CaptainArni/audio.cpp-gguf",
      "revision": "ac4d11eda6855ddedb16e42632e1a9376bfcfa81",
      "family": "ace_step",
      "precision": "XL Turbo Q8 DiT mixed GGUF",
      "files": [
        {
          "path": "ACE-Step1.5-GGUF/xl-turbo-q8dit/ace-step-1.5-xl-turbo-q8dit.gguf",
          "bytes": 10710565056,
          "sha256": "60ddf6d4ebec685c89fb451af8a7983aca65c58baa6aa6e5e25d168b4b7613f8",
          "git_blob": "09abc22c7c9b1bf2aced798f841d86145db921cb"
        }
      ],
      "session_options": {
        "ace_step.mem_saver": true
      },
      "load_options": {
        "ace_step.dit_model_path": "acestep-v15-xl-turbo"
      }
    }
  },
  "cases": [
    {
      "family_key": "ace_xl",
      "language": "English",
      "language_code": "en",
      "title": "Lantern in the Courtyard",
      "caption": "English lyrics, Original three-minute warm acoustic indie pop with a natural expressive adult female lead vocal, clear native-language diction, gentle fingerpicked acoustic guitar, mellow piano, light drums and bass, 88 BPM, 4/4 feel, airy intro, two storytelling verses, building pre-choruses, a memorable warm chorus, a quiet bridge, short instrumental interlude, fuller final chorus and a gentle resolving outro. No other-language ad-libs, no imitation of an existing artist or song.",
      "lyrics": "[Intro]\nMorning starts beneath a pale green sky\nA lantern waits beside the doorway\n\n[Verse 1]\nRain has rinsed the dust from every stone\nA small blue cup collects the silver drops\nI take the narrow street that leads me home\nWhile shutters open and the chimneys stop\nA sparrow lands beside the broken gate\nThe air is cool, the pavement smells of clay\n\n[Pre-Chorus]\nHear the quiet hurry of the town\nLet the little worries settle down\nWe can build a place for hope to grow\nWith the patient kindness that we sow\n\n[Chorus]\nLight a lantern in the courtyard tonight\nLet its amber glow make room for light\nPlant a seed beneath the morning rain\nGive the tired earth a breath again\nEvery gentle step can change the day\nWe can leave a kinder world along the way\n\n[Verse 2]\nOur neighbors bring a basket full of seeds\nWe clear the weeds and wash the empty pots\nA child is counting all the growing leaves\nAn older friend recalls the summer plots\nWe share the work and pass the water round\nNew little roots are finding warmer ground\n\n[Pre-Chorus]\nHear the quiet hurry of the town\nLet the little worries settle down\nWe can build a place for hope to grow\nWith the patient kindness that we sow\n\n[Chorus]\nLight a lantern in the courtyard tonight\nLet its amber glow make room for light\nPlant a seed beneath the morning rain\nGive the tired earth a breath again\nEvery gentle step can change the day\nWe can leave a kinder world along the way\n\n[Bridge]\nWhen the clouds return and shadows climb\nWe will tend the garden one leaf at a time\nHands may tire but still the rivers flow\nThe things we nurture teach us how to grow\n\n[Instrumental Break]\n\n[Final Chorus]\nLight a lantern in the courtyard tonight\nLet its amber glow make room for light\nPlant a seed beneath the morning rain\nGive the tired earth a breath again\nEvery gentle step can change the day\nWe can leave a kinder world along the way\n\n[Outro]\nWhen the morning finds our open door\nLeave a little more than what was here before",
      "seed": 28301,
      "target_duration_sec": 180,
      "source": "Freshly written original benchmark lyric, not an existing song; semantically close versions across EN/HI/BN.",
      "native_duration_policy": "Requested 180s, preserve actual native length even if shorter",
      "request_default": {
        "seed": 28301,
        "text": "English lyrics, Original three-minute warm acoustic indie pop with a natural expressive adult female lead vocal, clear native-language diction, gentle fingerpicked acoustic guitar, mellow piano, light drums and bass, 88 BPM, 4/4 feel, airy intro, two storytelling verses, building pre-choruses, a memorable warm chorus, a quiet bridge, short instrumental interlude, fuller final chorus and a gentle resolving outro. No other-language ad-libs, no imitation of an existing artist or song.",
        "lyrics": "[Intro]\nMorning starts beneath a pale green sky\nA lantern waits beside the doorway\n\n[Verse 1]\nRain has rinsed the dust from every stone\nA small blue cup collects the silver drops\nI take the narrow street that leads me home\nWhile shutters open and the chimneys stop\nA sparrow lands beside the broken gate\nThe air is cool, the pavement smells of clay\n\n[Pre-Chorus]\nHear the quiet hurry of the town\nLet the little worries settle down\nWe can build a place for hope to grow\nWith the patient kindness that we sow\n\n[Chorus]\nLight a lantern in the courtyard tonight\nLet its amber glow make room for light\nPlant a seed beneath the morning rain\nGive the tired earth a breath again\nEvery gentle step can change the day\nWe can leave a kinder world along the way\n\n[Verse 2]\nOur neighbors bring a basket full of seeds\nWe clear the weeds and wash the empty pots\nA child is counting all the growing leaves\nAn older friend recalls the summer plots\nWe share the work and pass the water round\nNew little roots are finding warmer ground\n\n[Pre-Chorus]\nHear the quiet hurry of the town\nLet the little worries settle down\nWe can build a place for hope to grow\nWith the patient kindness that we sow\n\n[Chorus]\nLight a lantern in the courtyard tonight\nLet its amber glow make room for light\nPlant a seed beneath the morning rain\nGive the tired earth a breath again\nEvery gentle step can change the day\nWe can leave a kinder world along the way\n\n[Bridge]\nWhen the clouds return and shadows climb\nWe will tend the garden one leaf at a time\nHands may tire but still the rivers flow\nThe things we nurture teach us how to grow\n\n[Instrumental Break]\n\n[Final Chorus]\nLight a lantern in the courtyard tonight\nLet its amber glow make room for light\nPlant a seed beneath the morning rain\nGive the tired earth a breath again\nEvery gentle step can change the day\nWe can leave a kinder world along the way\n\n[Outro]\nWhen the morning finds our open door\nLeave a little more than what was here before",
        "language": "en",
        "task_route": "text2music",
        "duration_sec": 180,
        "num_inference_steps": 8,
        "options": {
          "use_cot_caption": false
        }
      }
    },
    {
      "family_key": "ace_xl",
      "language": "Hindi",
      "language_code": "hi",
      "title": "Lantern in the Courtyard",
      "caption": "Hindi lyrics, Original three-minute warm acoustic indie pop with a natural expressive adult female lead vocal, clear native-language diction, gentle fingerpicked acoustic guitar, mellow piano, light drums and bass, 88 BPM, 4/4 feel, airy intro, two storytelling verses, building pre-choruses, a memorable warm chorus, a quiet bridge, short instrumental interlude, fuller final chorus and a gentle resolving outro. No other-language ad-libs, no imitation of an existing artist or song.",
      "lyrics": "[Intro]\nहल्के हरे गगन में सुबह जागी\nदरवाज़े के पास रखी है एक लालटेन\n\n[Verse 1]\nबारिश ने हर पत्थर की धूल धो डाली\nनीले प्याले में चाँदी सी बूँदें भरी\nसंकरी गली से मैं घर की ओर चला\nखिड़कियाँ खुलीं और धुआँ भी थम गया\nटूटे फाटक पर गौरैया आ बैठी\nठंडी हवा में मिट्टी की खुशबू फैली\n\n[Pre-Chorus]\nशहर की धीमी हलचल को सुन लो\nछोटी छोटी चिंताओं को थोड़ा रुकने दो\nउम्मीद के लिए एक जगह बनाएँ\nधीरज और दया के बीज लगाएँ\n\n[Chorus]\nआज रात आँगन में लालटेन जलाएँ\nउसकी सुनहरी लौ से उजियारा फैलाएँ\nसुबह की बारिश में एक बीज लगाएँ\nथकी हुई धरती को साँस दिलाएँ\nहर छोटा कदम बदल सकता है दिन\nराह में छोड़ें एक बेहतर दुनिया\n\n[Verse 2]\nपड़ोसी बीजों की टोकरी ले आए\nखरपतवार हटाकर खाली गमले धुलवाए\nएक बच्चा गिनता है उगते पत्ते\nबुज़ुर्ग सुनाते हैं गर्मियों के किस्से\nमिलकर काम करें और बाँटें पानी\nनई जड़ों को मिली मिट्टी सुहानी\n\n[Pre-Chorus]\nशहर की धीमी हलचल को सुन लो\nछोटी छोटी चिंताओं को थोड़ा रुकने दो\nउम्मीद के लिए एक जगह बनाएँ\nधीरज और दया के बीज लगाएँ\n\n[Chorus]\nआज रात आँगन में लालटेन जलाएँ\nउसकी सुनहरी लौ से उजियारा फैलाएँ\nसुबह की बारिश में एक बीज लगाएँ\nथकी हुई धरती को साँस दिलाएँ\nहर छोटा कदम बदल सकता है दिन\nराह में छोड़ें एक बेहतर दुनिया\n\n[Bridge]\nबादल लौटें और परछाइयाँ बढ़ जाएँ\nएक एक पत्ते को हम सँभालते जाएँ\nहाथ थकें फिर भी नदियाँ बहती जाएँ\nजो चीज़ें पालें वो हमें बढ़ना सिखाएँ\n\n[Instrumental Break]\n\n[Final Chorus]\nआज रात आँगन में लालटेन जलाएँ\nउसकी सुनहरी लौ से उजियारा फैलाएँ\nसुबह की बारिश में एक बीज लगाएँ\nथकी हुई धरती को साँस दिलाएँ\nहर छोटा कदम बदल सकता है दिन\nराह में छोड़ें एक बेहतर दुनिया\n\n[Outro]\nसुबह हमारे खुले दर पर जब आए\nजितना यहाँ था उससे ज़्यादा सौंप जाएँ",
      "seed": 28301,
      "target_duration_sec": 180,
      "source": "Freshly written original benchmark lyric, not an existing song; semantically close versions across EN/HI/BN.",
      "native_duration_policy": "Requested 180s, preserve actual native length even if shorter",
      "request_default": {
        "seed": 28301,
        "text": "Hindi lyrics, Original three-minute warm acoustic indie pop with a natural expressive adult female lead vocal, clear native-language diction, gentle fingerpicked acoustic guitar, mellow piano, light drums and bass, 88 BPM, 4/4 feel, airy intro, two storytelling verses, building pre-choruses, a memorable warm chorus, a quiet bridge, short instrumental interlude, fuller final chorus and a gentle resolving outro. No other-language ad-libs, no imitation of an existing artist or song.",
        "lyrics": "[Intro]\nहल्के हरे गगन में सुबह जागी\nदरवाज़े के पास रखी है एक लालटेन\n\n[Verse 1]\nबारिश ने हर पत्थर की धूल धो डाली\nनीले प्याले में चाँदी सी बूँदें भरी\nसंकरी गली से मैं घर की ओर चला\nखिड़कियाँ खुलीं और धुआँ भी थम गया\nटूटे फाटक पर गौरैया आ बैठी\nठंडी हवा में मिट्टी की खुशबू फैली\n\n[Pre-Chorus]\nशहर की धीमी हलचल को सुन लो\nछोटी छोटी चिंताओं को थोड़ा रुकने दो\nउम्मीद के लिए एक जगह बनाएँ\nधीरज और दया के बीज लगाएँ\n\n[Chorus]\nआज रात आँगन में लालटेन जलाएँ\nउसकी सुनहरी लौ से उजियारा फैलाएँ\nसुबह की बारिश में एक बीज लगाएँ\nथकी हुई धरती को साँस दिलाएँ\nहर छोटा कदम बदल सकता है दिन\nराह में छोड़ें एक बेहतर दुनिया\n\n[Verse 2]\nपड़ोसी बीजों की टोकरी ले आए\nखरपतवार हटाकर खाली गमले धुलवाए\nएक बच्चा गिनता है उगते पत्ते\nबुज़ुर्ग सुनाते हैं गर्मियों के किस्से\nमिलकर काम करें और बाँटें पानी\nनई जड़ों को मिली मिट्टी सुहानी\n\n[Pre-Chorus]\nशहर की धीमी हलचल को सुन लो\nछोटी छोटी चिंताओं को थोड़ा रुकने दो\nउम्मीद के लिए एक जगह बनाएँ\nधीरज और दया के बीज लगाएँ\n\n[Chorus]\nआज रात आँगन में लालटेन जलाएँ\nउसकी सुनहरी लौ से उजियारा फैलाएँ\nसुबह की बारिश में एक बीज लगाएँ\nथकी हुई धरती को साँस दिलाएँ\nहर छोटा कदम बदल सकता है दिन\nराह में छोड़ें एक बेहतर दुनिया\n\n[Bridge]\nबादल लौटें और परछाइयाँ बढ़ जाएँ\nएक एक पत्ते को हम सँभालते जाएँ\nहाथ थकें फिर भी नदियाँ बहती जाएँ\nजो चीज़ें पालें वो हमें बढ़ना सिखाएँ\n\n[Instrumental Break]\n\n[Final Chorus]\nआज रात आँगन में लालटेन जलाएँ\nउसकी सुनहरी लौ से उजियारा फैलाएँ\nसुबह की बारिश में एक बीज लगाएँ\nथकी हुई धरती को साँस दिलाएँ\nहर छोटा कदम बदल सकता है दिन\nराह में छोड़ें एक बेहतर दुनिया\n\n[Outro]\nसुबह हमारे खुले दर पर जब आए\nजितना यहाँ था उससे ज़्यादा सौंप जाएँ",
        "language": "hi",
        "task_route": "text2music",
        "duration_sec": 180,
        "num_inference_steps": 8,
        "options": {
          "use_cot_caption": false
        }
      }
    },
    {
      "family_key": "ace_xl",
      "language": "Bengali",
      "language_code": "bn",
      "title": "Lantern in the Courtyard",
      "caption": "Bengali lyrics, Original three-minute warm acoustic indie pop with a natural expressive adult female lead vocal, clear native-language diction, gentle fingerpicked acoustic guitar, mellow piano, light drums and bass, 88 BPM, 4/4 feel, airy intro, two storytelling verses, building pre-choruses, a memorable warm chorus, a quiet bridge, short instrumental interlude, fuller final chorus and a gentle resolving outro. No other-language ad-libs, no imitation of an existing artist or song.",
      "lyrics": "[Intro]\nহালকা সবুজ আকাশে জেগে ওঠে ভোর\nদুয়ারের পাশে অপেক্ষায় একটি লণ্ঠন\n\n[Verse 1]\nবৃষ্টি ধুয়ে দিল পাথরের সব ধুলো\nনীল পেয়ালায় জমল রুপালি ফোঁটা\nসরু গলি ধরে ফিরি আমার ঘরে\nজানালা খুলে যায় থেমে যায় ধোঁয়া\nভাঙা ফটকের পাশে বসে এক চড়ুই\nঠান্ডা হাওয়ায় ছড়ায় ভেজা মাটির গন্ধ\n\n[Pre-Chorus]\nশহরের মৃদু ব্যস্ততা শুনে নাও\nছোট ছোট চিন্তাগুলো থামতে দাও\nআশার জন্য একটু জায়গা গড়ি\nধৈর্য আর মমতার বীজটি বুনি\n\n[Chorus]\nআজ রাতে উঠোনে এক লণ্ঠন জ্বালি\nসোনালি আলোয় অন্ধকারটা সরাই\nভোরের বৃষ্টিতে একটি বীজ বুনি\nক্লান্ত এই মাটিকে আবার শ্বাস দিই\nপ্রতিটি কোমল পদক্ষেপ বদলায় দিন\nপথে রেখে যাই মমতার এক পৃথিবী\n\n[Verse 2]\nপ্রতিবেশী আনে বীজের ভরা ঝুড়ি\nআগাছা সরিয়ে ধুয়ে নিই সব টব\nএকটি শিশু গুনছে নতুন পাতাগুলি\nবয়স্ক বন্ধু বলে গ্রীষ্মদিনের গল্প\nকাজটি ভাগ করি আর জল ঘুরিয়ে দিই\nনতুন শিকড় পায় উষ্ণ মাটির ঘর\n\n[Pre-Chorus]\nশহরের মৃদু ব্যস্ততা শুনে নাও\nছোট ছোট চিন্তাগুলো থামতে দাও\nআশার জন্য একটু জায়গা গড়ি\nধৈর্য আর মমতার বীজটি বুনি\n\n[Chorus]\nআজ রাতে উঠোনে এক লণ্ঠন জ্বালি\nসোনালি আলোয় অন্ধকারটা সরাই\nভোরের বৃষ্টিতে একটি বীজ বুনি\nক্লান্ত এই মাটিকে আবার শ্বাস দিই\nপ্রতিটি কোমল পদক্ষেপ বদলায় দিন\nপথে রেখে যাই মমতার এক পৃথিবী\n\n[Bridge]\nমেঘেরা ফিরলে ছায়াগুলো লম্বা হলে\nএকটি করে পাতার যত্ন নেব আমরা\nহাত ক্লান্ত হলেও নদী বয়ে চলে\nযা কিছু বড় করি শেখায় বড় হতে\n\n[Instrumental Break]\n\n[Final Chorus]\nআজ রাতে উঠোনে এক লণ্ঠন জ্বালি\nসোনালি আলোয় অন্ধকারটা সরাই\nভোরের বৃষ্টিতে একটি বীজ বুনি\nক্লান্ত এই মাটিকে আবার শ্বাস দিই\nপ্রতিটি কোমল পদক্ষেপ বদলায় দিন\nপথে রেখে যাই মমতার এক পৃথিবী\n\n[Outro]\nভোর এসে পৌঁছলে আমাদের খোলা দ্বারে\nযা ছিল তার চেয়ে কিছু বেশি রেখে যাই",
      "seed": 28301,
      "target_duration_sec": 180,
      "source": "Freshly written original benchmark lyric, not an existing song; semantically close versions across EN/HI/BN.",
      "native_duration_policy": "Requested 180s, preserve actual native length even if shorter",
      "request_default": {
        "seed": 28301,
        "text": "Bengali lyrics, Original three-minute warm acoustic indie pop with a natural expressive adult female lead vocal, clear native-language diction, gentle fingerpicked acoustic guitar, mellow piano, light drums and bass, 88 BPM, 4/4 feel, airy intro, two storytelling verses, building pre-choruses, a memorable warm chorus, a quiet bridge, short instrumental interlude, fuller final chorus and a gentle resolving outro. No other-language ad-libs, no imitation of an existing artist or song.",
        "lyrics": "[Intro]\nহালকা সবুজ আকাশে জেগে ওঠে ভোর\nদুয়ারের পাশে অপেক্ষায় একটি লণ্ঠন\n\n[Verse 1]\nবৃষ্টি ধুয়ে দিল পাথরের সব ধুলো\nনীল পেয়ালায় জমল রুপালি ফোঁটা\nসরু গলি ধরে ফিরি আমার ঘরে\nজানালা খুলে যায় থেমে যায় ধোঁয়া\nভাঙা ফটকের পাশে বসে এক চড়ুই\nঠান্ডা হাওয়ায় ছড়ায় ভেজা মাটির গন্ধ\n\n[Pre-Chorus]\nশহরের মৃদু ব্যস্ততা শুনে নাও\nছোট ছোট চিন্তাগুলো থামতে দাও\nআশার জন্য একটু জায়গা গড়ি\nধৈর্য আর মমতার বীজটি বুনি\n\n[Chorus]\nআজ রাতে উঠোনে এক লণ্ঠন জ্বালি\nসোনালি আলোয় অন্ধকারটা সরাই\nভোরের বৃষ্টিতে একটি বীজ বুনি\nক্লান্ত এই মাটিকে আবার শ্বাস দিই\nপ্রতিটি কোমল পদক্ষেপ বদলায় দিন\nপথে রেখে যাই মমতার এক পৃথিবী\n\n[Verse 2]\nপ্রতিবেশী আনে বীজের ভরা ঝুড়ি\nআগাছা সরিয়ে ধুয়ে নিই সব টব\nএকটি শিশু গুনছে নতুন পাতাগুলি\nবয়স্ক বন্ধু বলে গ্রীষ্মদিনের গল্প\nকাজটি ভাগ করি আর জল ঘুরিয়ে দিই\nনতুন শিকড় পায় উষ্ণ মাটির ঘর\n\n[Pre-Chorus]\nশহরের মৃদু ব্যস্ততা শুনে নাও\nছোট ছোট চিন্তাগুলো থামতে দাও\nআশার জন্য একটু জায়গা গড়ি\nধৈর্য আর মমতার বীজটি বুনি\n\n[Chorus]\nআজ রাতে উঠোনে এক লণ্ঠন জ্বালি\nসোনালি আলোয় অন্ধকারটা সরাই\nভোরের বৃষ্টিতে একটি বীজ বুনি\nক্লান্ত এই মাটিকে আবার শ্বাস দিই\nপ্রতিটি কোমল পদক্ষেপ বদলায় দিন\nপথে রেখে যাই মমতার এক পৃথিবী\n\n[Bridge]\nমেঘেরা ফিরলে ছায়াগুলো লম্বা হলে\nএকটি করে পাতার যত্ন নেব আমরা\nহাত ক্লান্ত হলেও নদী বয়ে চলে\nযা কিছু বড় করি শেখায় বড় হতে\n\n[Instrumental Break]\n\n[Final Chorus]\nআজ রাতে উঠোনে এক লণ্ঠন জ্বালি\nসোনালি আলোয় অন্ধকারটা সরাই\nভোরের বৃষ্টিতে একটি বীজ বুনি\nক্লান্ত এই মাটিকে আবার শ্বাস দিই\nপ্রতিটি কোমল পদক্ষেপ বদলায় দিন\nপথে রেখে যাই মমতার এক পৃথিবী\n\n[Outro]\nভোর এসে পৌঁছলে আমাদের খোলা দ্বারে\nযা ছিল তার চেয়ে কিছু বেশি রেখে যাই",
        "language": "bn",
        "task_route": "text2music",
        "duration_sec": 180,
        "num_inference_steps": 8,
        "options": {
          "use_cot_caption": false
        }
      }
    },
    {
      "family_key": "flash",
      "language": "English",
      "language_code": "en",
      "title": "Lantern in the Courtyard",
      "caption": "English lyrics, Original three-minute warm acoustic indie pop with a natural expressive adult female lead vocal, clear native-language diction, gentle fingerpicked acoustic guitar, mellow piano, light drums and bass, 88 BPM, 4/4 feel, airy intro, two storytelling verses, building pre-choruses, a memorable warm chorus, a quiet bridge, short instrumental interlude, fuller final chorus and a gentle resolving outro. No other-language ad-libs, no imitation of an existing artist or song.",
      "lyrics": "[Intro]\nMorning starts beneath a pale green sky\nA lantern waits beside the doorway\n\n[Verse 1]\nRain has rinsed the dust from every stone\nA small blue cup collects the silver drops\nI take the narrow street that leads me home\nWhile shutters open and the chimneys stop\nA sparrow lands beside the broken gate\nThe air is cool, the pavement smells of clay\n\n[Pre-Chorus]\nHear the quiet hurry of the town\nLet the little worries settle down\nWe can build a place for hope to grow\nWith the patient kindness that we sow\n\n[Chorus]\nLight a lantern in the courtyard tonight\nLet its amber glow make room for light\nPlant a seed beneath the morning rain\nGive the tired earth a breath again\nEvery gentle step can change the day\nWe can leave a kinder world along the way\n\n[Verse 2]\nOur neighbors bring a basket full of seeds\nWe clear the weeds and wash the empty pots\nA child is counting all the growing leaves\nAn older friend recalls the summer plots\nWe share the work and pass the water round\nNew little roots are finding warmer ground\n\n[Pre-Chorus]\nHear the quiet hurry of the town\nLet the little worries settle down\nWe can build a place for hope to grow\nWith the patient kindness that we sow\n\n[Chorus]\nLight a lantern in the courtyard tonight\nLet its amber glow make room for light\nPlant a seed beneath the morning rain\nGive the tired earth a breath again\nEvery gentle step can change the day\nWe can leave a kinder world along the way\n\n[Bridge]\nWhen the clouds return and shadows climb\nWe will tend the garden one leaf at a time\nHands may tire but still the rivers flow\nThe things we nurture teach us how to grow\n\n[Instrumental Break]\n\n[Final Chorus]\nLight a lantern in the courtyard tonight\nLet its amber glow make room for light\nPlant a seed beneath the morning rain\nGive the tired earth a breath again\nEvery gentle step can change the day\nWe can leave a kinder world along the way\n\n[Outro]\nWhen the morning finds our open door\nLeave a little more than what was here before",
      "seed": 28301,
      "target_duration_sec": 180,
      "source": "Freshly written original benchmark lyric, not an existing song; semantically close versions across EN/HI/BN.",
      "native_duration_policy": "Requested 180s, preserve actual native length even if shorter",
      "request_default": {
        "seed": 28301,
        "text": "English lyrics, Original three-minute warm acoustic indie pop with a natural expressive adult female lead vocal, clear native-language diction, gentle fingerpicked acoustic guitar, mellow piano, light drums and bass, 88 BPM, 4/4 feel, airy intro, two storytelling verses, building pre-choruses, a memorable warm chorus, a quiet bridge, short instrumental interlude, fuller final chorus and a gentle resolving outro. No other-language ad-libs, no imitation of an existing artist or song.",
        "lyrics": "[Intro]\nMorning starts beneath a pale green sky\nA lantern waits beside the doorway\n\n[Verse 1]\nRain has rinsed the dust from every stone\nA small blue cup collects the silver drops\nI take the narrow street that leads me home\nWhile shutters open and the chimneys stop\nA sparrow lands beside the broken gate\nThe air is cool, the pavement smells of clay\n\n[Pre-Chorus]\nHear the quiet hurry of the town\nLet the little worries settle down\nWe can build a place for hope to grow\nWith the patient kindness that we sow\n\n[Chorus]\nLight a lantern in the courtyard tonight\nLet its amber glow make room for light\nPlant a seed beneath the morning rain\nGive the tired earth a breath again\nEvery gentle step can change the day\nWe can leave a kinder world along the way\n\n[Verse 2]\nOur neighbors bring a basket full of seeds\nWe clear the weeds and wash the empty pots\nA child is counting all the growing leaves\nAn older friend recalls the summer plots\nWe share the work and pass the water round\nNew little roots are finding warmer ground\n\n[Pre-Chorus]\nHear the quiet hurry of the town\nLet the little worries settle down\nWe can build a place for hope to grow\nWith the patient kindness that we sow\n\n[Chorus]\nLight a lantern in the courtyard tonight\nLet its amber glow make room for light\nPlant a seed beneath the morning rain\nGive the tired earth a breath again\nEvery gentle step can change the day\nWe can leave a kinder world along the way\n\n[Bridge]\nWhen the clouds return and shadows climb\nWe will tend the garden one leaf at a time\nHands may tire but still the rivers flow\nThe things we nurture teach us how to grow\n\n[Instrumental Break]\n\n[Final Chorus]\nLight a lantern in the courtyard tonight\nLet its amber glow make room for light\nPlant a seed beneath the morning rain\nGive the tired earth a breath again\nEvery gentle step can change the day\nWe can leave a kinder world along the way\n\n[Outro]\nWhen the morning finds our open door\nLeave a little more than what was here before",
        "options": {
          "duration_sec": 180,
          "num_inference_steps": 15,
          "language": "en"
        }
      }
    },
    {
      "family_key": "flash",
      "language": "Hindi",
      "language_code": "hi",
      "title": "Lantern in the Courtyard",
      "caption": "Hindi lyrics, Original three-minute warm acoustic indie pop with a natural expressive adult female lead vocal, clear native-language diction, gentle fingerpicked acoustic guitar, mellow piano, light drums and bass, 88 BPM, 4/4 feel, airy intro, two storytelling verses, building pre-choruses, a memorable warm chorus, a quiet bridge, short instrumental interlude, fuller final chorus and a gentle resolving outro. No other-language ad-libs, no imitation of an existing artist or song.",
      "lyrics": "[Intro]\nहल्के हरे गगन में सुबह जागी\nदरवाज़े के पास रखी है एक लालटेन\n\n[Verse 1]\nबारिश ने हर पत्थर की धूल धो डाली\nनीले प्याले में चाँदी सी बूँदें भरी\nसंकरी गली से मैं घर की ओर चला\nखिड़कियाँ खुलीं और धुआँ भी थम गया\nटूटे फाटक पर गौरैया आ बैठी\nठंडी हवा में मिट्टी की खुशबू फैली\n\n[Pre-Chorus]\nशहर की धीमी हलचल को सुन लो\nछोटी छोटी चिंताओं को थोड़ा रुकने दो\nउम्मीद के लिए एक जगह बनाएँ\nधीरज और दया के बीज लगाएँ\n\n[Chorus]\nआज रात आँगन में लालटेन जलाएँ\nउसकी सुनहरी लौ से उजियारा फैलाएँ\nसुबह की बारिश में एक बीज लगाएँ\nथकी हुई धरती को साँस दिलाएँ\nहर छोटा कदम बदल सकता है दिन\nराह में छोड़ें एक बेहतर दुनिया\n\n[Verse 2]\nपड़ोसी बीजों की टोकरी ले आए\nखरपतवार हटाकर खाली गमले धुलवाए\nएक बच्चा गिनता है उगते पत्ते\nबुज़ुर्ग सुनाते हैं गर्मियों के किस्से\nमिलकर काम करें और बाँटें पानी\nनई जड़ों को मिली मिट्टी सुहानी\n\n[Pre-Chorus]\nशहर की धीमी हलचल को सुन लो\nछोटी छोटी चिंताओं को थोड़ा रुकने दो\nउम्मीद के लिए एक जगह बनाएँ\nधीरज और दया के बीज लगाएँ\n\n[Chorus]\nआज रात आँगन में लालटेन जलाएँ\nउसकी सुनहरी लौ से उजियारा फैलाएँ\nसुबह की बारिश में एक बीज लगाएँ\nथकी हुई धरती को साँस दिलाएँ\nहर छोटा कदम बदल सकता है दिन\nराह में छोड़ें एक बेहतर दुनिया\n\n[Bridge]\nबादल लौटें और परछाइयाँ बढ़ जाएँ\nएक एक पत्ते को हम सँभालते जाएँ\nहाथ थकें फिर भी नदियाँ बहती जाएँ\nजो चीज़ें पालें वो हमें बढ़ना सिखाएँ\n\n[Instrumental Break]\n\n[Final Chorus]\nआज रात आँगन में लालटेन जलाएँ\nउसकी सुनहरी लौ से उजियारा फैलाएँ\nसुबह की बारिश में एक बीज लगाएँ\nथकी हुई धरती को साँस दिलाएँ\nहर छोटा कदम बदल सकता है दिन\nराह में छोड़ें एक बेहतर दुनिया\n\n[Outro]\nसुबह हमारे खुले दर पर जब आए\nजितना यहाँ था उससे ज़्यादा सौंप जाएँ",
      "seed": 28301,
      "target_duration_sec": 180,
      "source": "Freshly written original benchmark lyric, not an existing song; semantically close versions across EN/HI/BN.",
      "native_duration_policy": "Requested 180s, preserve actual native length even if shorter",
      "request_default": {
        "seed": 28301,
        "text": "Hindi lyrics, Original three-minute warm acoustic indie pop with a natural expressive adult female lead vocal, clear native-language diction, gentle fingerpicked acoustic guitar, mellow piano, light drums and bass, 88 BPM, 4/4 feel, airy intro, two storytelling verses, building pre-choruses, a memorable warm chorus, a quiet bridge, short instrumental interlude, fuller final chorus and a gentle resolving outro. No other-language ad-libs, no imitation of an existing artist or song.",
        "lyrics": "[Intro]\nहल्के हरे गगन में सुबह जागी\nदरवाज़े के पास रखी है एक लालटेन\n\n[Verse 1]\nबारिश ने हर पत्थर की धूल धो डाली\nनीले प्याले में चाँदी सी बूँदें भरी\nसंकरी गली से मैं घर की ओर चला\nखिड़कियाँ खुलीं और धुआँ भी थम गया\nटूटे फाटक पर गौरैया आ बैठी\nठंडी हवा में मिट्टी की खुशबू फैली\n\n[Pre-Chorus]\nशहर की धीमी हलचल को सुन लो\nछोटी छोटी चिंताओं को थोड़ा रुकने दो\nउम्मीद के लिए एक जगह बनाएँ\nधीरज और दया के बीज लगाएँ\n\n[Chorus]\nआज रात आँगन में लालटेन जलाएँ\nउसकी सुनहरी लौ से उजियारा फैलाएँ\nसुबह की बारिश में एक बीज लगाएँ\nथकी हुई धरती को साँस दिलाएँ\nहर छोटा कदम बदल सकता है दिन\nराह में छोड़ें एक बेहतर दुनिया\n\n[Verse 2]\nपड़ोसी बीजों की टोकरी ले आए\nखरपतवार हटाकर खाली गमले धुलवाए\nएक बच्चा गिनता है उगते पत्ते\nबुज़ुर्ग सुनाते हैं गर्मियों के किस्से\nमिलकर काम करें और बाँटें पानी\nनई जड़ों को मिली मिट्टी सुहानी\n\n[Pre-Chorus]\nशहर की धीमी हलचल को सुन लो\nछोटी छोटी चिंताओं को थोड़ा रुकने दो\nउम्मीद के लिए एक जगह बनाएँ\nधीरज और दया के बीज लगाएँ\n\n[Chorus]\nआज रात आँगन में लालटेन जलाएँ\nउसकी सुनहरी लौ से उजियारा फैलाएँ\nसुबह की बारिश में एक बीज लगाएँ\nथकी हुई धरती को साँस दिलाएँ\nहर छोटा कदम बदल सकता है दिन\nराह में छोड़ें एक बेहतर दुनिया\n\n[Bridge]\nबादल लौटें और परछाइयाँ बढ़ जाएँ\nएक एक पत्ते को हम सँभालते जाएँ\nहाथ थकें फिर भी नदियाँ बहती जाएँ\nजो चीज़ें पालें वो हमें बढ़ना सिखाएँ\n\n[Instrumental Break]\n\n[Final Chorus]\nआज रात आँगन में लालटेन जलाएँ\nउसकी सुनहरी लौ से उजियारा फैलाएँ\nसुबह की बारिश में एक बीज लगाएँ\nथकी हुई धरती को साँस दिलाएँ\nहर छोटा कदम बदल सकता है दिन\nराह में छोड़ें एक बेहतर दुनिया\n\n[Outro]\nसुबह हमारे खुले दर पर जब आए\nजितना यहाँ था उससे ज़्यादा सौंप जाएँ",
        "options": {
          "duration_sec": 180,
          "num_inference_steps": 15,
          "language": "hi"
        }
      }
    },
    {
      "family_key": "yue2",
      "language": "English",
      "language_code": "en",
      "title": "Lantern in the Courtyard",
      "caption": "English lyrics, Original three-minute warm acoustic indie pop with a natural expressive adult female lead vocal, clear native-language diction, gentle fingerpicked acoustic guitar, mellow piano, light drums and bass, 88 BPM, 4/4 feel, airy intro, two storytelling verses, building pre-choruses, a memorable warm chorus, a quiet bridge, short instrumental interlude, fuller final chorus and a gentle resolving outro. No other-language ad-libs, no imitation of an existing artist or song.",
      "lyrics": "[Intro]\nMorning starts beneath a pale green sky\nA lantern waits beside the doorway\n\n[Verse 1]\nRain has rinsed the dust from every stone\nA small blue cup collects the silver drops\nI take the narrow street that leads me home\nWhile shutters open and the chimneys stop\nA sparrow lands beside the broken gate\nThe air is cool, the pavement smells of clay\n\n[Pre-Chorus]\nHear the quiet hurry of the town\nLet the little worries settle down\nWe can build a place for hope to grow\nWith the patient kindness that we sow\n\n[Chorus]\nLight a lantern in the courtyard tonight\nLet its amber glow make room for light\nPlant a seed beneath the morning rain\nGive the tired earth a breath again\nEvery gentle step can change the day\nWe can leave a kinder world along the way\n\n[Verse 2]\nOur neighbors bring a basket full of seeds\nWe clear the weeds and wash the empty pots\nA child is counting all the growing leaves\nAn older friend recalls the summer plots\nWe share the work and pass the water round\nNew little roots are finding warmer ground\n\n[Pre-Chorus]\nHear the quiet hurry of the town\nLet the little worries settle down\nWe can build a place for hope to grow\nWith the patient kindness that we sow\n\n[Chorus]\nLight a lantern in the courtyard tonight\nLet its amber glow make room for light\nPlant a seed beneath the morning rain\nGive the tired earth a breath again\nEvery gentle step can change the day\nWe can leave a kinder world along the way\n\n[Bridge]\nWhen the clouds return and shadows climb\nWe will tend the garden one leaf at a time\nHands may tire but still the rivers flow\nThe things we nurture teach us how to grow\n\n[Instrumental Break]\n\n[Final Chorus]\nLight a lantern in the courtyard tonight\nLet its amber glow make room for light\nPlant a seed beneath the morning rain\nGive the tired earth a breath again\nEvery gentle step can change the day\nWe can leave a kinder world along the way\n\n[Outro]\nWhen the morning finds our open door\nLeave a little more than what was here before",
      "seed": 28301,
      "target_duration_sec": 180,
      "source": "Freshly written original benchmark lyric, not an existing song; semantically close versions across EN/HI/BN.",
      "native_duration_policy": "Model-native semantic target 176–184s, no padding or forced time stretch",
      "request_default": {
        "seed": 28301,
        "text": "[Intro]\nMorning starts beneath a pale green sky\nA lantern waits beside the doorway\n\n[Verse 1]\nRain has rinsed the dust from every stone\nA small blue cup collects the silver drops\nI take the narrow street that leads me home\nWhile shutters open and the chimneys stop\nA sparrow lands beside the broken gate\nThe air is cool, the pavement smells of clay\n\n[Pre-Chorus]\nHear the quiet hurry of the town\nLet the little worries settle down\nWe can build a place for hope to grow\nWith the patient kindness that we sow\n\n[Chorus]\nLight a lantern in the courtyard tonight\nLet its amber glow make room for light\nPlant a seed beneath the morning rain\nGive the tired earth a breath again\nEvery gentle step can change the day\nWe can leave a kinder world along the way\n\n[Verse 2]\nOur neighbors bring a basket full of seeds\nWe clear the weeds and wash the empty pots\nA child is counting all the growing leaves\nAn older friend recalls the summer plots\nWe share the work and pass the water round\nNew little roots are finding warmer ground\n\n[Pre-Chorus]\nHear the quiet hurry of the town\nLet the little worries settle down\nWe can build a place for hope to grow\nWith the patient kindness that we sow\n\n[Chorus]\nLight a lantern in the courtyard tonight\nLet its amber glow make room for light\nPlant a seed beneath the morning rain\nGive the tired earth a breath again\nEvery gentle step can change the day\nWe can leave a kinder world along the way\n\n[Bridge]\nWhen the clouds return and shadows climb\nWe will tend the garden one leaf at a time\nHands may tire but still the rivers flow\nThe things we nurture teach us how to grow\n\n[Instrumental Break]\n\n[Final Chorus]\nLight a lantern in the courtyard tonight\nLet its amber glow make room for light\nPlant a seed beneath the morning rain\nGive the tired earth a breath again\nEvery gentle step can change the day\nWe can leave a kinder world along the way\n\n[Outro]\nWhen the morning finds our open door\nLeave a little more than what was here before",
        "lyrics": "[Intro]\nMorning starts beneath a pale green sky\nA lantern waits beside the doorway\n\n[Verse 1]\nRain has rinsed the dust from every stone\nA small blue cup collects the silver drops\nI take the narrow street that leads me home\nWhile shutters open and the chimneys stop\nA sparrow lands beside the broken gate\nThe air is cool, the pavement smells of clay\n\n[Pre-Chorus]\nHear the quiet hurry of the town\nLet the little worries settle down\nWe can build a place for hope to grow\nWith the patient kindness that we sow\n\n[Chorus]\nLight a lantern in the courtyard tonight\nLet its amber glow make room for light\nPlant a seed beneath the morning rain\nGive the tired earth a breath again\nEvery gentle step can change the day\nWe can leave a kinder world along the way\n\n[Verse 2]\nOur neighbors bring a basket full of seeds\nWe clear the weeds and wash the empty pots\nA child is counting all the growing leaves\nAn older friend recalls the summer plots\nWe share the work and pass the water round\nNew little roots are finding warmer ground\n\n[Pre-Chorus]\nHear the quiet hurry of the town\nLet the little worries settle down\nWe can build a place for hope to grow\nWith the patient kindness that we sow\n\n[Chorus]\nLight a lantern in the courtyard tonight\nLet its amber glow make room for light\nPlant a seed beneath the morning rain\nGive the tired earth a breath again\nEvery gentle step can change the day\nWe can leave a kinder world along the way\n\n[Bridge]\nWhen the clouds return and shadows climb\nWe will tend the garden one leaf at a time\nHands may tire but still the rivers flow\nThe things we nurture teach us how to grow\n\n[Instrumental Break]\n\n[Final Chorus]\nLight a lantern in the courtyard tonight\nLet its amber glow make room for light\nPlant a seed beneath the morning rain\nGive the tired earth a breath again\nEvery gentle step can change the day\nWe can leave a kinder world along the way\n\n[Outro]\nWhen the morning finds our open door\nLeave a little more than what was here before",
        "options": {
          "style": "English lyrics, Original three-minute warm acoustic indie pop with a natural expressive adult female lead vocal, clear native-language diction, gentle fingerpicked acoustic guitar, mellow piano, light drums and bass, 88 BPM, 4/4 feel, airy intro, two storytelling verses, building pre-choruses, a memorable warm chorus, a quiet bridge, short instrumental interlude, fuller final chorus and a gentle resolving outro. No other-language ad-libs, no imitation of an existing artist or song.",
          "cot": "full",
          "num_inference_steps": 8,
          "semantic_min_tokens": 4400,
          "semantic_max_tokens": 4600,
          "export_semantic": true
        }
      }
    }
  ],
  "language_policy": {
    "ace_xl": [
      "en",
      "hi",
      "bn"
    ],
    "flash": [
      "en",
      "hi"
    ],
    "yue2": [
      "en"
    ],
    "unsupported_requested": "Flash Bengali absent from documented language list; YuE2 Hindi/Bengali not supported. Do not manufacture outputs for these."
  },
  "gpu_preflight_min_free_mib": {
    "ace_xl": 13000,
    "flash": 10000,
    "yue2": 11000
  },
  "cache_policy": {
    "new_work": "/kaggle/temp/music_3min",
    "output": "/kaggle/working/music_3min",
    "reuse_read_only_previous": "/kaggle/temp/music_q8_retest",
    "clean": "Remove only new runner's family weights after server stops; preserve previous cache and all outputs."
  }
}''')
RUNTIME_VERSION="audio.cpp v0.9.9"
SOURCE_RECORD="Freshly written original matched lyrics embedded in this runner and its published manifest; no external song or reference audio."
RUNTIME_DOCS={
 "ace_xl":"https://github.com/0xShug0/audio.cpp/blob/v0.9.9/docs/models/ace_step.md",
 "flash":"https://github.com/0xShug0/audio.cpp/blob/v0.9.9/docs/models/ace_music.md",
 "yue2":"https://github.com/0xShug0/audio.cpp/blob/v0.9.9/docs/models/yue2.md",
 "api":"https://github.com/0xShug0/audio.cpp/blob/v0.9.9/app/server/api.md#schema-taskrequest",
 "release":"https://github.com/0xShug0/audio.cpp/releases/tag/v0.9.9"}
# Known publisher metadata explicitly validated by HEAD revision/size+SHA before use.
# Fetch uses pinned revision, never model latest; no HF token or external inference.
LOCAL_HTTP=urllib.request.build_opener(urllib.request.ProxyHandler({}))
ACTIVE_WORK=None
REUSE_CACHE=None
class ValidationError(RuntimeError): pass

def digest(path):
    h=hashlib.sha256()
    with Path(path).open("rb") as f:
        for block in iter(lambda:f.read(8*1024*1024),b""): h.update(block)
    return h.hexdigest()

def bytes_sha(b): return hashlib.sha256(b).hexdigest()
def canonical(o): return json.dumps(o,ensure_ascii=False,sort_keys=True,separators=(",",":")).encode("utf-8")
def atomic_json(path,obj):
    path=Path(path); path.parent.mkdir(parents=True,exist_ok=True)
    part=path.with_suffix(path.suffix+".tmp")
    part.write_text(json.dumps(obj,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    part.replace(path)

def verify(path,item):
    return (path.is_file() and path.stat().st_size==item["bytes"] and digest(path)==item["sha256"])

def safe_runtime_env(work):
    # Keep only required runtime/CUDA variables; never send tokens or secrets to subprocesses.
    names=("PATH","LD_LIBRARY_PATH","LANG","LC_ALL","SSL_CERT_FILE","SSL_CERT_DIR","CURL_CA_BUNDLE","REQUESTS_CA_BUNDLE","CUDA_HOME","CUDA_PATH","NVIDIA_DRIVER_CAPABILITIES","NVIDIA_VISIBLE_DEVICES","TMPDIR")
    e={k:os.environ[k] for k in names if k in os.environ}
    home=work/"safe-home";home.mkdir(exist_ok=True,parents=True)
    e["HOME"]=str(home)
    e["CUDA_VISIBLE_DEVICES"]="0"
    return e

def download(url,dest,expected,env):
    dest.parent.mkdir(parents=True,exist_ok=True)
    if verify(dest,expected): return dest
    if dest.exists(): dest.unlink()
    # Reuse only exact SHA-verified historic artifacts, without modifying the old directory.
    if REUSE_CACHE is not None and ACTIVE_WORK is not None:
        try: previous=REUSE_CACHE/dest.relative_to(ACTIVE_WORK)
        except ValueError: previous=None
        if previous is not None and previous!=dest and previous.is_file() and verify(previous,expected):
            try: os.link(previous,dest);kind="hard link"
            except OSError:
                if shutil.disk_usage(dest.parent).free < expected["bytes"]+500_000_000:raise RuntimeError("Insufficient disk space to copy verified previous cache")
                shutil.copy2(previous,dest);kind="copy"
            if not verify(dest,expected):
                dest.unlink();raise ValidationError("Reused artifact mismatch: "+dest.name)
            print("Reused SHA-verified historic cache",dest.name,"via",kind,flush=True)
            return dest
    part=dest.with_suffix(dest.suffix+".part")
    if part.exists() and part.stat().st_size>expected["bytes"]: part.unlink()
    for attempt in range(1,4):
        if part.exists() and part.stat().st_size==expected["bytes"]:
            if verify(part,expected): part.replace(dest);return dest
            part.unlink()
        if shutil.disk_usage(dest.parent).free < expected["bytes"]-(part.stat().st_size if part.exists() else 0)+500_000_000:
            raise RuntimeError("Insufficient disk space for pinned file "+dest.name)
        print("Download pinned",dest.name,"attempt",attempt,"expected bytes",expected["bytes"],flush=True)
        cmd=["curl","-q","-fL","--retry","2","--retry-delay","4","--connect-timeout","30","--continue-at","-","--output",str(part),url]
        res=subprocess.run(cmd,env=env)
        if res.returncode and part.exists() and part.stat().st_size<expected["bytes"]: time.sleep(5)
        if part.exists() and part.stat().st_size==expected["bytes"]:
            if verify(part,expected): part.replace(dest);return dest
            part.unlink()  # complete but mismatched, never load
    raise ValidationError("Pinned download incomplete or SHA-256 mismatch: "+dest.name)

def extract_runtime(archive,to):
    to.mkdir(parents=True,exist_ok=True)
    with tarfile.open(archive) as t: t.extractall(to,filter="data")
def locate_server(work,env):
    run=work/"runtime";run.mkdir(exist_ok=True,parents=True)
    marker=run/"runtime-verified.json"
    expect=DATA["assets"]
    main_name="audio-v0.9.9-bin-ubuntu-x64-cuda12.8-colab.tar.gz"
    cuda_name="audio-v0.9.9-cudart-ubuntu-x64-cuda12.8.tar.gz"
    # Verify the downloaded release archive each invocation; stale marker/file never certifies a changed executable.
    arc=download(expect[main_name]["url"],work/"assets"/main_name,expect[main_name],env)
    saved=json.loads(marker.read_text()) if marker.is_file() else {}
    server_path=Path(saved["server"]) if "server" in saved else None
    if (saved.get("release_sha256")!=expect[main_name]["sha256"] or server_path is None or
       not server_path.is_file() or digest(server_path)!=saved.get("server_sha256")):
        extract_runtime(arc,run)
    choices=sorted(p for p in run.rglob("audiocpp_server") if p.is_file())
    if not choices: raise RuntimeError("Pinned runtime server executable not found")
    cli=choices[0];cli.chmod(cli.stat().st_mode|0o111)
    def libs():
        return ":".join(sorted({str(p.parent) for p in run.rglob("*.so*") if p.is_file()})) +":"+env.get("LD_LIBRARY_PATH","")
    env["LD_LIBRARY_PATH"]=libs()
    result=subprocess.run(["ldd",str(cli)],env=env,capture_output=True,text=True)
    if "not found" in result.stdout+result.stderr:
        dep=download(expect[cuda_name]["url"],work/"assets"/cuda_name,expect[cuda_name],env)
        extract_runtime(dep,run/"cudart");env["LD_LIBRARY_PATH"]=libs()
        result=subprocess.run(["ldd",str(cli)],env=env,capture_output=True,text=True)
    if result.returncode or "not found" in result.stdout+result.stderr: raise RuntimeError("Pinned runtime library resolution failed")
    h=subprocess.run([str(cli),"--help"],env=env,capture_output=True,text=True)
    if h.returncode not in (0,1) or "--model" not in h.stdout+h.stderr: raise RuntimeError("Pinned runtime interface help check failed")
    atomic_json(marker,{"release_sha256":expect[main_name]["sha256"],"server_sha256":digest(cli),"server":str(cli)})
    return cli

def model_files(work,key,env):
    m=DATA["manifest"][key]; folder=work/"weights"/key; folder.mkdir(exist_ok=True,parents=True)
    for item in m["files"]:
        url="https://huggingface.co/"+m["repo"]+"/resolve/"+m["revision"]+"/"+item["path"]
        download(url,folder/item["path"],item,env)
    return folder

def request_for(case,flash_language="explicit",yue2_cot="full"):
    key=case["family_key"]
    if key=="ace_xl":
        return {"seed":case["seed"],"text":case["caption"],"lyrics":case["lyrics"],"language":case["language_code"],"task_route":"text2music","duration_sec":180,"num_inference_steps":8,"options":{"use_cot_caption":False}}
    if key=="flash":
        # Flash supports EN/HI, not BN. Offline memory saver level 2 releases planner stages.
        return {"seed":case["seed"],"text":case["caption"],"lyrics":case["lyrics"],"options":{"duration_sec":180,"num_inference_steps":15,"language":case["language_code"] if flash_language=="explicit" else "auto"}}
    # Native duration target: semantic codec tokens are 25 frames/s per v0.9.9 docs.
    # Accept EOS between 4400 and 4600 tokens (~176-184 seconds), no padding or speed changes.
    return {"seed":case["seed"],"text":case["lyrics"],"lyrics":case["lyrics"],"options":{"style":case["caption"],"cot":yue2_cot,"num_inference_steps":8,"semantic_min_tokens":4400,"semantic_max_tokens":4600,"export_semantic":True}}

def case_id(case,a):
    key=case["family_key"]
    if key=="ace_xl":return "ace_xl_180s_"+case["language_code"]
    if key=="flash":return "flash_q8_180s_"+a.flash_language+"_"+case["language_code"]
    return "yue2_q8_180s_cot_"+a.yue2_cot+"_"+case["language_code"]

def gpu_free_for(key):
    # Conservative preflight: prevent known impossible loads; successful load is still required.
    parts=[x.strip() for x in gpu_query().split(",")]
    total,used=int(parts[1]),int(parts[2]);free=total-used
    need={"ace_xl":13000,"flash":10000,"yue2":11000}[key]
    print("GPU memory preflight",key,"total",total,"free",free,"minimum",need,"MiB",flush=True)
    if free<need:raise RuntimeError(f"Insufficient free GPU memory for {key}: {free} MiB available; preflight floor {need} MiB. Stop other session; no CPU fallback.")
    return {"gpu_total_MiB":total,"gpu_used_before_load_MiB":used,"gpu_free_before_load_MiB":free,"min_free_MiB":need}

def gpu_query():
    # Whole-GPU resident memory sampling; not a per-process allocator metric.
    return subprocess.check_output(["nvidia-smi","-i","0","--query-gpu=name,memory.total,memory.used,driver_version,compute_cap","--format=csv,noheader,nounits"],text=True).strip()
def mem_used():
    return int(gpu_query().split(",")[2].strip())

class MemoryWatch:
    def __init__(self): self.peak=None;self.baseline=None;self.count=0;self.stop=threading.Event()
    def run(self):
        while not self.stop.is_set():
            try:
                n=mem_used();self.count+=1
                if self.baseline is None:self.baseline=n
                self.peak=n if self.peak is None else max(self.peak,n)
            except (ValueError,subprocess.SubprocessError,OSError):pass
            self.stop.wait(0.5)
    def __enter__(self):
        self.thread=threading.Thread(target=self.run,daemon=True);self.thread.start();return self
    def __exit__(self,*exc):self.stop.set();self.thread.join(timeout=3)
    def result(self): return {"whole_GPU_used_MiB_baseline_sample":self.baseline,"whole_GPU_used_MiB_peak_sample":self.peak,"memory_samples":self.count,"method":"nvidia-smi GPU0 at approximately 0.5s, includes all other allocations"}

def get_json(url,timeout):
    with LOCAL_HTTP.open(url,timeout=timeout) as response:return json.load(response)
def start_server(cli,env,work,key,folder):
    m=DATA["manifest"][key]
    with socket.socket() as s:s.bind(("127.0.0.1",0));port=s.getsockname()[1]
    base=f"http://127.0.0.1:{port}"
    model=(folder/m["files"][0]["path"]) if key in ("flash","ace_xl") else folder
    args=[str(cli),"--host","127.0.0.1","--port",str(port),"--no-ui","--backend","cuda","--threads","4","--task","gen","--mode","offline","--model-id","benchmark","--family",m["family"],"--model",str(model),"--log"]
    if key=="ace_xl":args+=["--session-option","ace_step.mem_saver=true","--load-option","ace_step.dit_model_path=acestep-v15-xl-turbo"]
    elif key=="flash":args+=["--session-option","ace_music.mem_saver_level=2"]
    else:args+=["--session-option","yue2.model_gguf=yue2-3b-q8_0.gguf","--session-option","yue2.vae_gguf=yue2-vae-f16.gguf","--session-option","yue2.mem_saver=true","--session-option","yue2.attention=auto"]
    log=work/(key+"_server.log")
    start=time.monotonic()
    with log.open("w") as f:
        proc=subprocess.Popen(args,env=env,cwd=str(cli.parent),stdout=f,stderr=subprocess.STDOUT)
    try:
        for _ in range(360):
            if proc.poll() is not None:
                raise RuntimeError("Pinned server exited before readiness, code "+str(proc.returncode)+". Inspect temporary server log (not archived automatically).")
            try:
                with LOCAL_HTTP.open(base+"/health",timeout=2) as r:
                    if r.status==200:return proc,base,time.monotonic()-start,args
            except (OSError,ValueError):pass
            time.sleep(2)
        raise RuntimeError("Native server readiness timeout")
    except BaseException:
        stop_server(proc);raise

def stop_server(proc):
    if proc is not None and proc.poll() is None:
        proc.terminate()
        try:proc.wait(timeout=20)
        except subprocess.TimeoutExpired:proc.kill();proc.wait()

def decode_b64(s):
    if not isinstance(s,str) or not s:raise ValidationError("Missing base64 waveform/artifact")
    if s.startswith("data:"):s=s.split(",",1)[1]
    return base64.b64decode(s,validate=True)

def wave_metrics(pcm):
    if pcm[:4]!=b"RIFF" or pcm[8:12]!=b"WAVE":raise ValidationError("Response is not a RIFF WAVE")
    with wave.open(io.BytesIO(pcm),"rb") as w:
        sr=w.getframerate();channels=w.getnchannels();fmt=w.getsampwidth();frames=w.getnframes();buf=w.readframes(frames)
    if (sr,channels,fmt)!=(48000,2,2):raise ValidationError("Expected native PCM16 48k stereo, got "+str((sr,channels,fmt)))
    if len(buf)!=frames*channels*fmt:raise ValidationError("Truncated PCM")
    seq=array.array("h");seq.frombytes(buf)
    if sys.byteorder!="little":seq.byteswap()
    if not seq:raise ValidationError("Empty PCM")
    peak=max(abs(min(seq)),abs(max(seq)))/32768
    rms=math.sqrt(math.fsum(v*v for v in seq)/len(seq))/32768
    nclose=sum(abs(v)/32768>=0.9999 for v in seq)
    if frames/sr<5 or not math.isfinite(rms) or rms<=0.0005:raise ValidationError("Silent/too short native waveform")
    return {"native_seconds":frames/sr,"sample_rate":sr,"channels":channels,"frames":frames,"sample_format":"PCM16LE","sample_peak":peak,"rms":rms,"near_fullscale_samples_abs_ge_0_9999":nclose,"original_sha256":bytes_sha(pcm),"raw_wav_bytes":len(pcm)}

def write_artifacts(case_dir,ans):
    rows=[]
    for i,obj in enumerate(ans.get("artifacts",[]) or []):
        if not isinstance(obj,dict):raise ValidationError("Malformed artifact object")
        item={k:obj[k] for k in ("id","kind","meta") if k in obj}
        payload=obj.get("payload")
        if payload:
            b=decode_b64(payload)
            if len(b)>64*1024*1024:raise ValidationError("Unexpected artifact >64MiB; not silently archived")
            raw_id=re.sub(r"[^a-zA-Z0-9_.-]","_",str(obj.get("id","artifact")))[:80]
            ext=".abc" if obj.get("id")=="score" or "abc" in str(obj.get("meta","")).lower() else ".bin"
            f=f"artifact-{i:02d}-{raw_id}{ext}"
            (case_dir/f).write_bytes(b);item.update(file=f,sha256=bytes_sha(b),bytes=len(b))
        rows.append(item)
    return rows

def zip_case(out,case_dir):
    dest=out/(case_dir.name+".zip")
    tmp=dest.with_suffix(".zip.tmp")
    with zipfile.ZipFile(tmp,"w",compression=zipfile.ZIP_DEFLATED,compresslevel=3) as z:
        for f in sorted(case_dir.iterdir()):
            if f.is_file() and f.name in ("input.json","metrics.json","native.wav","response-metadata.json","listening.mp3") or (f.is_file() and f.name.startswith("artifact-")):
                z.write(f,case_dir.name+"/"+f.name)
    with zipfile.ZipFile(tmp) as z:
        if z.testzip():raise ValidationError("ZIP CRC failed")
    tmp.replace(dest)
    return dest

def summary(out):
    rows=[]
    for f in sorted((out/"cases").glob("*/metrics.json")):
        data=json.loads(f.read_text()); rows.append(data)
    atomic_json(out/"summary.json",{"records":rows,"verified_cases":sum(x.get("status")=="native_audio_validated" for x in rows),"failed_cases":sum(x.get("status")!="native_audio_validated" for x in rows),"note":"Status records only; failed or not-started items are not successful outputs."})

def resume_verified(d,req):
    if not (d/"input.json").is_file() or not (d/"metrics.json").is_file() or not (d/"native.wav").is_file():return False
    try:
        inp=json.loads((d/"input.json").read_text()); m=json.loads((d/"metrics.json").read_text())
        if inp["actual_request"]!=req or m["status"]!="native_audio_validated" or m["original_sha256"]!=digest(d/"native.wav"):return False
        # Verify declared artifacts (if any) before skipping. Regenerate archive if it was missing.
        for art in m.get("generated_artifacts",[]):
            if art.get("file") and digest(d/art["file"])!=art["sha256"]:return False
        if m.get("listening_copy") and digest(d/m["listening_copy"]["file"])!=m["listening_copy"]["sha256"]:return False
        return True
    except (KeyError,OSError,ValueError):return False

def run_case(out,case,req,base,ready_s,a):
    d=out/"cases"/case_id(case,a);d.mkdir(exist_ok=True,parents=True)
    # Never destroy a previously successful run on changed request, or mix stale files.
    if resume_verified(d,req):
        zp=zip_case(out,d); summary(out); print("RESUME_VERIFIED",d.name,zp,flush=True);return True
    if (d/"metrics.json").exists() and json.loads((d/"metrics.json").read_text()).get("status")=="native_audio_validated":
        raise RuntimeError("Existing successful but mismatched artifact; use fresh --out instead of replacing output: "+d.name)
    for f in d.iterdir():
        if f.is_file() and (f.name in ["native.wav","response-metadata.json","listening.mp3"] or f.name.startswith("artifact-")):f.unlink()
    key=case["family_key"];manifest=DATA["manifest"][key]
    evidence={"source_record":SOURCE_RECORD,"name":d.name,"family":manifest["family"],"precision":manifest["precision"],"original_input":case,"actual_request":req,"actual_request_sha256":bytes_sha(canonical(req)),"checkpoint_manifest":manifest,"runtime_version":RUNTIME_VERSION,"runtime_assets":DATA["assets"],"runtime_docs":RUNTIME_DOCS}
    atomic_json(d/"input.json",evidence)
    print("START",d.name,flush=True)
    start=time.monotonic()
    try:
        with MemoryWatch() as watch:
            payload=canonical({"model":"benchmark","request":req})
            u=urllib.request.Request(base+"/v1/tasks/run",data=payload,headers={"Content-Type":"application/json"},method="POST")
            with LOCAL_HTTP.open(u,timeout=a.timeout) as response:
                if response.status!=200:raise RuntimeError("Non-200 native server response")
                ans=json.load(response)
            infer_time=time.monotonic()-start
        pcm=decode_b64(ans.get("audio"));m=wave_metrics(pcm)
        (d/"native.wav").write_bytes(pcm);assert digest(d/"native.wav")==m["original_sha256"]
        artifact_error=None
        try: arts=write_artifacts(d,ans)
        except Exception as err:
            arts=[]; artifact_error=type(err).__name__+" (generated native WAV preserved)"
        # A separately labeled compressed listening copy, not a changed native output.
        mp3=None
        if shutil.which("ffmpeg"):
            copy=d/"listening.mp3";res=subprocess.run(["ffmpeg","-hide_banner","-loglevel","error","-y","-i",str(d/"native.wav"),"-map","0:a:0","-c:a","libmp3lame","-b:a","192k",str(copy)],capture_output=True)
            if res.returncode==0 and copy.is_file() and copy.stat().st_size>0:mp3={"file":copy.name,"bytes":copy.stat().st_size,"sha256":digest(copy),"note":"MP3 encoder only; no trim/pad/speed/pitch/gain changes"}
            elif copy.exists():copy.unlink()
        response_meta={k:ans[k] for k in ("sample_rate","channels","timing","language","text") if k in ans}
        response_meta["artifacts"]=arts
        atomic_json(d/"response-metadata.json",response_meta)
        m.update({"case":d.name,"status":"native_audio_validated","family":manifest["family"],"precision":manifest["precision"],"language":case["language"],"language_code":case["language_code"],"actual_request_sha256":evidence["actual_request_sha256"],"seed":case["seed"],"target_duration_sec":180,"native_duration_delta_s":m["native_seconds"]-180,"native_duration_status":"within 0.10s of 180" if abs(m["native_seconds"]-180)<=0.10 else ("near target (within 5s)" if abs(m["native_seconds"]-180)<=5 else "native duration differs; not padded"),"server_ready_seconds":ready_s,"generation_wall_s":infer_time,"wall_per_native_audio_s":infer_time/m["native_seconds"],"server_timing":ans.get("timing"),"native_artifact_score_present":any(x.get("id")=="score" or str(x.get("file","")).endswith(".abc") for x in arts),"generated_artifacts":arts,"artifact_error":artifact_error,"listening_copy":mp3,"model_checkpoint":manifest,"metrics_limitations":"Waveform/duration/speed only. No singing ASR or listening claim. Raw WAV unaltered; separately encoded MP3, if present."})
        m.update(watch.result())
        atomic_json(d/"metrics.json",m);del pcm,ans;gc.collect()
        zp=zip_case(out,d); summary(out); print("VERIFIED",d.name,m["native_seconds"],m["generation_wall_s"],"archive",zp,flush=True)
        return True
    except Exception as e:
        # Do not print response bodies/URLs or credentials. No substitute output.
        atomic_json(d/"metrics.json",{"case":d.name,"status":"failed","error_type":type(e).__name__,"error":str(e)[:400] if isinstance(e,(ValidationError,RuntimeError,ValueError)) else "Native generation request failed; inspect temporary process log.","elapsed_seconds":time.monotonic()-start,"actual_request_sha256":evidence["actual_request_sha256"]})
        zip_case(out,d);summary(out);print("FAILED",d.name,type(e).__name__,flush=True);return False

def main_run(a):
    global ACTIVE_WORK,REUSE_CACHE
    out=a.out;out.mkdir(exist_ok=True,parents=True);(out/"cases").mkdir(exist_ok=True)
    work=a.work
    try:work.mkdir(exist_ok=True,parents=True);test=work/".write-test";test.write_text("ok");test.unlink()
    except OSError:
        work=Path("/tmp/music_3min");work.mkdir(exist_ok=True,parents=True)
    ACTIVE_WORK=work;REUSE_CACHE=a.reuse_cache
    if REUSE_CACHE is not None and REUSE_CACHE.resolve()==ACTIVE_WORK.resolve():raise ValueError("Reuse cache must be distinct from the new runner cache")
    env=safe_runtime_env(work)
    gpu=gpu_query();print("GPU:",gpu,flush=True)
    if "NVIDIA" not in gpu and "Tesla" not in gpu:raise RuntimeError("Unexpected GPU; no CPU fallback")
    atomic_json(out/"run-provenance.json",{"runtime":RUNTIME_VERSION,"gpu_0":gpu,"manifest":DATA["manifest"],"assets":DATA["assets"],"source_record":SOURCE_RECORD,"run_family":a.family,"flash_language":a.flash_language,"yue2_cot":a.yue2_cot})
    cli=locate_server(work,env)
    keys=("ace_xl","flash","yue2") if a.family=="all" else (a.family,)
    failures=[]
    for key in keys:
        selected=[c for c in DATA["cases"] if c["family_key"]==key and (a.language is None or c["language_code"]==a.language)]
        if not selected:continue
        proc=None;folder=work/"weights"/key
        try:
            pending=[c for c in selected if not resume_verified(out/"cases"/case_id(c,a),request_for(c,a.flash_language,a.yue2_cot))]
            for c in selected:
                if c not in pending:zip_case(out,out/"cases"/case_id(c,a))
            if not pending:summary(out);continue
            gpu_before=gpu_free_for(key)
            need_bytes=sum(f["bytes"] for f in DATA["manifest"][key]["files"])
            cached=sum((folder/f["path"]).stat().st_size for f in DATA["manifest"][key]["files"] if (folder/f["path"]).is_file())
            # Reserve room for unpacking and native audio/archives independently.
            if shutil.disk_usage(work).free < max(0,need_bytes-cached)+2_000_000_000:raise RuntimeError("Insufficient temporary disk for pinned checkpoint and runtime")
            if shutil.disk_usage(out).free < 600_000_000:raise RuntimeError("Insufficient output disk for raw 180s WAVs and archives")
            folder=model_files(work,key,env)
            proc,base,ready,args=start_server(cli,env,work,key,folder)
            # Actual serving options recorded without environment/credentials.
            atomic_json(out/(key+"-runtime.json"),{"model_family":key,"server_argv":args,"server_readiness_s":ready,"gpu_preflight":gpu_before,"runtime":RUNTIME_VERSION,"server_sha256":digest(cli)})
            for j,c in enumerate(pending):
                # Restart only if server actually exited; never run two models concurrently.
                if proc.poll() is not None:
                    stop_server(proc);proc,base,ready,args=start_server(cli,env,work,key,folder)
                ok=run_case(out,c,request_for(c,a.flash_language,a.yue2_cot),base,ready,a)
                if not ok:failures.append(case_id(c,a))
                # Make completed raw WAV+per-result zip visible immediately.
                print("CHECKPOINT",out/(case_id(c,a)+".zip"),flush=True)
        except Exception as e:
            atomic_json(out/(key+"-setup-error.json"),{"status":"blocked","type":type(e).__name__,"detail":str(e)[:300] if isinstance(e,(ValidationError,RuntimeError)) else "Setup failed; no inferred output."})
            failures.append(key); print("BLOCKED",key,type(e).__name__,flush=True)
        finally:
            stop_server(proc);gc.collect()
            if not a.keep_weights and folder.exists():
                shutil.rmtree(folder);print("Deleted this runner’s dedicated model cache",folder.name,flush=True)
        summary(out)
    print("FINISHED; failures",failures,"reports and per-case archives:",out,flush=True)
    return int(bool(failures))

def validate_only():
    assert len(DATA["cases"])==6
    actual={(c["family_key"],c["language_code"]) for c in DATA["cases"]}
    assert actual=={("ace_xl","en"),("ace_xl","hi"),("ace_xl","bn"),("flash","en"),("flash","hi"),("yue2","en")}
    source_by_lang={}
    for c in DATA["cases"]:
        assert c["seed"]==28301 and c["lyrics"].startswith("[Intro]\n") and "[Chorus]\n" in c["lyrics"] and "[Bridge]\n" in c["lyrics"]
        assert c["caption"].startswith(c["language"]+" lyrics, ")
        assert c["target_duration_sec"]==180 and len(c["lyrics"].splitlines())>=55
        if c["language_code"] in source_by_lang:assert source_by_lang[c["language_code"]]==(c["caption"],c["lyrics"])
        source_by_lang[c["language_code"]]=(c["caption"],c["lyrics"])
        r=request_for(c)
        assert r==c["request_default"]
        assert r["lyrics"]==c["lyrics"] and r["seed"]==c["seed"]
        if c["family_key"]=="ace_xl":
            assert r["text"]==c["caption"] and r["duration_sec"]==180 and r["language"]==c["language_code"] and r["task_route"]=="text2music" and r["num_inference_steps"]==8
        elif c["family_key"]=="flash":
            assert r["text"]==c["caption"] and r["options"]=={"duration_sec":180,"num_inference_steps":15,"language":c["language_code"]}
            assert request_for(c,"auto")["options"]["language"]=="auto"
        else:
            assert r["text"]==c["lyrics"] and r["options"]=={"style":c["caption"],"cot":"full","num_inference_steps":8,"semantic_min_tokens":4400,"semantic_max_tokens":4600,"export_semantic":True}
            assert request_for(c,yue2_cot="off")["options"]["cot"]=="off"
        assert all(c[k] for k in ("caption","lyrics","source"))
    for m in DATA["manifest"].values():
        assert len(m["revision"])==40
        for f in m["files"]: assert len(f["sha256"])==64 and f["bytes"]>0
    # Static test of PCM validation (alternating DC stress fixture, not music).
    # 5.1s PCM16 stereo test waveform; no actual model inference.
    def fixture(nonzero):
        b=io.BytesIO()
        with wave.open(b,"wb") as w:
            w.setnchannels(2);w.setsampwidth(2);w.setframerate(48000)
            samples=array.array("h",[1000,-1000] if nonzero else [0,0])
            w.writeframes(samples.tobytes()*244800)
        return b.getvalue()
    m=wave_metrics(fixture(True));assert abs(m["native_seconds"]-5.1)<1e-9 and m["rms"]>0.001
    try:wave_metrics(fixture(False))
    except ValidationError:pass
    else:raise AssertionError("Silence should be rejected")
    try:wave_metrics(b"not wav")
    except ValidationError:pass
    else:raise AssertionError("Non-WAV should be rejected")
    print("Static validation PASS: six matched fresh-original 180s song targets, three supported families, exact language matrix, pinned Q8 manifests, per-family request options and 48k stereo PCM/silence gates. NO GPU INFERENCE PERFORMED.")

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--family",choices=["ace_xl","flash","yue2","all"],default="all")
    p.add_argument("--language",choices=["en","hi","bn"],default=None)
    p.add_argument("--flash-language",choices=["explicit","auto"],default="explicit")
    p.add_argument("--yue2-cot",choices=["full","off"],default="full")
    p.add_argument("--out",type=Path,default=Path("/kaggle/working/music_3min"))
    p.add_argument("--work",type=Path,default=Path("/kaggle/temp/music_3min"))
    p.add_argument("--reuse-cache",type=Path,default=Path("/kaggle/temp/music_q8_retest"),help="Check historical pinned files by exact SHA and hardlink or copy; never delete that earlier cache")
    p.add_argument("--timeout",type=float,default=3600)
    p.add_argument("--keep-weights",action="store_true",help="Opt in to retain this runner’s checkpoint cache; by default cleanup after each family stops")
    p.add_argument("--validate-only",action="store_true")
    a=p.parse_args()
    validate_only()
    if a.validate_only:return 0
    if not str(a.out).startswith("/kaggle/working/"):raise ValueError("Choose an output folder under /kaggle/working/ for interactive downloads")
    if a.out.resolve()==Path("/kaggle/working/music_q8_retest").resolve():raise ValueError("Refusing to reuse historical result directory")
    if a.language and a.family!="all" and not any(c["family_key"]==a.family and c["language_code"]==a.language for c in DATA["cases"]):raise ValueError("Requested language not supported in this matched long-form matrix")
    return main_run(a)

if __name__=="__main__":raise SystemExit(main())
