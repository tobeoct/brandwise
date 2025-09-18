import { extendTheme } from '@chakra-ui/react'

const theme = extendTheme({
  colors: {
    brand: {
      50: '#FFF1F1',   // Light cream white
      100: '#F8E6F7',  // Very light purple
      200: '#E9B3FB',  // Light purple
      300: '#D199F7',  // Medium light purple
      400: '#B266F2',  // Medium purple
      500: '#6F00FF',  // Primary bright purple
      600: '#5A00CC',  // Darker purple
      700: '#450099',  // Dark purple
      800: '#300066',  // Very dark purple
      900: '#3B0270',  // Deepest purple
    },
    purple: {
      50: '#FFF1F1',
      100: '#F8E6F7',
      200: '#E9B3FB',
      300: '#D199F7',
      400: '#B266F2',
      500: '#6F00FF',
      600: '#5A00CC',
      700: '#450099',
      800: '#300066',
      900: '#3B0270',
    },
    lavender: {
      50: '#FFF1F1',
      100: '#F8E6F7',
      200: '#E9B3FB',
      300: '#D199F7',
      400: '#B266F2',
      500: '#E9B3FB',
    },
    cream: {
      50: '#FFF1F1',
      100: '#FFFAFA',
      200: '#FFF5F5',
      300: '#FFF0F0',
      400: '#FFEBEB',
      500: '#FFF1F1',
    },
  },
  fonts: {
    heading: '"Zalando Sans Expanded", sans-serif',
    body: '"Inter", sans-serif',
  },
  styles: {
    global: {
      body: {
        fontFamily: '"Inter", sans-serif',
        bg: 'white',
      },
    },
  },
  components: {
    Heading: {
      baseStyle: {
        fontFamily: '"Zalando Sans Expanded", sans-serif',
        fontWeight: 'semibold',
      },
    },
    Text: {
      baseStyle: {
        fontFamily: '"Inter", sans-serif',
      },
    },
    Button: {
      baseStyle: {
        fontWeight: 'semibold',
      },
      variants: {
        solid: {
          bg: 'brand.500',
          color: 'white',
          _hover: {
            bg: 'brand.600',
          },
        },
        outline: {
          borderColor: 'brand.500',
          color: 'brand.500',
          _hover: {
            bg: 'brand.50',
          },
        },
      },
    },
    Card: {
      baseStyle: {
        container: {
          bg: 'white',
          borderRadius: 'xl',
          overflow: 'hidden',
        },
      },
    },
  },
})

export default theme