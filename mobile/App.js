import React from 'react';
import { Text, View, Button, Image, ActivityIndicator, ScrollView } from 'react-native';
import * as ImagePicker from 'expo-image-picker';

export default function App() {
  const [image, setImage] = React.useState(null);
  const [uploading, setUploading] = React.useState(false);
  const apiBase = 'http://localhost:8000';
  const memberId = 'member-1';

  const pickImage = async () => {
    const result = await ImagePicker.launchCameraAsync({ quality: 0.6 });
    if (!result.canceled && result.assets && result.assets.length > 0) {
      setImage(result.assets[0].uri);
    }
  };

  const uploadMealPhoto = async () => {
    if (!image) return;
    try {
      setUploading(true);
      const form = new FormData();
      form.append('file', {
        uri: image,
        name: 'meal.jpg',
        type: 'image/jpeg'
      });
      form.append('timestamp', new Date().toISOString());
      const res = await fetch(`${apiBase}/api/members/${memberId}/meal-photos`, {
        method: 'POST',
        headers: {
          'Authorization': 'Bearer user-1:family-1'
        },
        body: form
      });
      const json = await res.json();
      if (!res.ok) {
        setLastResult({ error: json });
      } else {
        setLastResult(json);
      }
    } catch (e) {
      setLastResult({ error: String(e) });
    } finally {
      setUploading(false);
    }
  };

  return (
    <ScrollView contentContainerStyle={{flexGrow:1,alignItems:'center',justifyContent:'center',padding:16}}>
      <Text style={{fontSize:18, marginBottom:12}}>Family Health OS - Prototype</Text>

      <View style={{flexDirection:'row',gap:12,marginTop:12}}>
        <Button title="Capture Meal Photo" onPress={pickImage} />
      </View>

      {image && <Image source={{uri:image}} style={{width:240,height:160,marginTop:12}} />}

      <View style={{flexDirection:'row',gap:12,marginTop:12}}>
        <Button title="Upload Meal Photo" onPress={uploadMealPhoto} disabled={!image} />
      </View>

      {uploading && <ActivityIndicator style={{marginTop:12}} />}
    </ScrollView>
  );
}
