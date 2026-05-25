import { useState, useRef } from 'react';
import {
  View, Text, StyleSheet, TouchableOpacity,
  Dimensions, Animated, StatusBar
} from 'react-native';
import { COLORS } from '../../constants/colors';

const { width } = Dimensions.get('window');

const slides = [
  {
    id: '1',
    emoji: '🔨',
    title: 'Trouvez l\'artisan idéal\nprès de chez vous',
    description: 'Des professionnels qualifiés pour tous vos besoins au Togo. Une plateforme sécurisée pour vos projets de maison et bureau.',
  },
  {
    id: '2',
    emoji: '💬',
    title: 'Discutez et fixez\nvos rendez-vous',
    description: 'Chattez directement avec l\'artisan, négociez le prix et prenez un rendez-vous en quelques secondes.',
  },
  {
    id: '3',
    emoji: '📱',
    title: 'Payez en toute\nsécurité avec TMoney',
    description: 'Réglez vos prestations via TMoney ou Moov Money. Simple, rapide et sécurisé.',
  },
];

export default function OnboardingScreen({ navigation }) {
  const [currentIndex, setCurrentIndex] = useState(0);

  const handleNext = () => {
    if (currentIndex < slides.length - 1) {
      setCurrentIndex(currentIndex + 1);
    } else {
      navigation.replace('Login');
    }
  };

  const handleSkip = () => navigation.replace('Login');

  const slide = slides[currentIndex];

  return (
    <View style={styles.container}>
      <StatusBar barStyle="dark-content" backgroundColor={COLORS.white} />

      {/* Header */}
      <View style={styles.header}>
        <Text style={styles.headerTitle}>Artisan Connect</Text>
        <TouchableOpacity onPress={handleSkip}>
          <Text style={styles.skipText}>Passer</Text>
        </TouchableOpacity>
      </View>

      {/* Slide actif */}
      <View style={styles.slide}>
        <View style={styles.imagePlaceholder}>
          <Text style={styles.slideEmoji}>{slide.emoji}</Text>
          <View style={styles.badge}>
            <Text style={styles.badgeText}>✓ Certifié Qualité</Text>
          </View>
        </View>

        <View style={styles.textContainer}>
          <Text style={styles.title}>{slide.title}</Text>
          <Text style={styles.description}>{slide.description}</Text>
        </View>
      </View>

      {/* Footer */}
      <View style={styles.footer}>
        {/* Dots */}
        <View style={styles.dotsContainer}>
          {slides.map((_, index) => (
            <View
              key={index}
              style={[
                styles.dot,
                {
                  width: index === currentIndex ? 24 : 8,
                  opacity: index === currentIndex ? 1 : 0.3,
                },
              ]}
            />
          ))}
        </View>

        <TouchableOpacity style={styles.nextButton} onPress={handleNext}>
          <Text style={styles.nextButtonText}>
            {currentIndex === slides.length - 1 ? 'Commencer' : 'Suivant →'}
          </Text>
        </TouchableOpacity>

        <Text style={styles.stepText}>
          Étape {currentIndex + 1} sur {slides.length}
        </Text>
      </View>
    </View>
  );
}

const styles = StyleSheet.create({
  container: {
    flex: 1,
    backgroundColor: COLORS.white,
  },
  header: {
    flexDirection: 'row',
    justifyContent: 'space-between',
    alignItems: 'center',
    paddingHorizontal: 24,
    paddingTop: 50,
    paddingBottom: 10,
  },
  headerTitle: {
    fontSize: 18,
    fontWeight: '700',
    color: COLORS.primary,
  },
  skipText: {
    fontSize: 14,
    color: COLORS.textGrey,
    fontWeight: '500',
  },
  slide: {
    flex: 1,
    paddingHorizontal: 24,
  },
  imagePlaceholder: {
    flex: 1,
    backgroundColor: '#1A3A5C',
    borderRadius: 20,
    alignItems: 'center',
    justifyContent: 'center',
    position: 'relative',
    marginBottom: 10,
  },
  slideEmoji: {
    fontSize: 80,
  },
  badge: {
    position: 'absolute',
    bottom: 20,
    right: 20,
    backgroundColor: COLORS.success,
    paddingHorizontal: 12,
    paddingVertical: 6,
    borderRadius: 20,
  },
  badgeText: {
    color: COLORS.white,
    fontSize: 12,
    fontWeight: '600',
  },
  textContainer: {
    paddingTop: 24,
    paddingBottom: 10,
  },
  title: {
    fontSize: 26,
    fontWeight: '800',
    color: COLORS.textDark,
    lineHeight: 34,
    marginBottom: 12,
  },
  description: {
    fontSize: 15,
    color: COLORS.textGrey,
    lineHeight: 22,
  },
  footer: {
    paddingHorizontal: 24,
    paddingBottom: 40,
    alignItems: 'center',
  },
  dotsContainer: {
    flexDirection: 'row',
    alignItems: 'center',
    marginBottom: 24,
    gap: 6,
  },
  dot: {
    height: 8,
    borderRadius: 4,
    backgroundColor: COLORS.primary,
  },
  nextButton: {
    backgroundColor: COLORS.primary,
    width: '100%',
    paddingVertical: 16,
    borderRadius: 14,
    alignItems: 'center',
    marginBottom: 12,
  },
  nextButtonText: {
    color: COLORS.white,
    fontSize: 16,
    fontWeight: '700',
  },
  stepText: {
    fontSize: 12,
    color: COLORS.textGrey,
  },
});