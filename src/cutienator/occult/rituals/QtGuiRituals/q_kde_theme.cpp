//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qkdetheme_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtCore/qglobal.h>
#include <QtGui/qtguiglobal.h>
#include <QtGui/private/qtguiglobal_p.h>
#if defined(Q_OS_UNIX) && QT_CONFIG(settings) && QT_CONFIG(dbus) && (QT_CONFIG(xcb) || QT_CONFIG(wayland))
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qkdetheme_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qvariant.h>
#include <QtCore/qfileinfo.h>
#include <QtGui/qicon.h>
#include <QtCore/qsize.h>
#include <QtGui/qpixmap.h>
#if QT_CONFIG(shortcut)
#include <QtGui/qkeysequence.h>
#endif
#include <QtCore/qlist.h>
#include <cstring>

//  A QKdeTheme that Python can take functions over in. Every QKdeTheme
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef const QVariant * (*CuteQKdeThemeCall0)(const void *, int, int *);
typedef const QIcon * (*CuteQKdeThemeCall1)(const void *, const QFileInfo *, int, int *);
typedef void * (*CuteQKdeThemeCall2)(const void *, int, int *);
typedef int (*CuteQKdeThemeCall3)(const void *, int *);
typedef void (*CuteQKdeThemeCall4)(const void *, int, int *);
typedef void * (*CuteQKdeThemeCall5)(const void *, int, int *);
#if QT_CONFIG(dbus)
typedef void * (*CuteQKdeThemeCall6)(const void *, int *);
#endif  // QT_CONFIG(dbus)
#if !defined(QT_NO_SYSTEMTRAYICON)
#if QT_CONFIG(dbus) && QT_CONFIG(systemtrayicon)
typedef void * (*CuteQKdeThemeCall7)(const void *, int *);
#endif  // QT_CONFIG(dbus) && QT_CONFIG(systemtrayicon)
#endif  // !defined(QT_NO_SYSTEMTRAYICON)
typedef void * (*CuteQKdeThemeCall8)(const void *, int *);
typedef void * (*CuteQKdeThemeCall9)(const void *, int *);
typedef void (*CuteQKdeThemeCall10)(const void *, int *);
typedef bool (*CuteQKdeThemeCall11)(const void *, int, int *);
typedef void * (*CuteQKdeThemeCall12)(const void *, int, int *);
typedef const QPixmap * (*CuteQKdeThemeCall13)(const void *, int, const QSizeF *, int *);
typedef void * (*CuteQKdeThemeCall14)(const void *, const QString *, int *);
#if QT_CONFIG(shortcut)
typedef const QList<QKeySequence> * (*CuteQKdeThemeCall15)(const void *, int, int *);
#endif  // QT_CONFIG(shortcut)
typedef QString * (*CuteQKdeThemeCall16)(const void *, int, int *);
#if QT_CONFIG(shortcut)
typedef const QKeySequence * (*CuteQKdeThemeCall17)(const void *, int, int *);
#endif  // QT_CONFIG(shortcut)
typedef int (*CuteQKdeThemeCall18)(const void *, int *);
typedef int (*CuteQKdeThemeCall19)(const void *, int *);
class CuteQKdeTheme : public QKdeTheme {
public:
  using QKdeTheme::QKdeTheme;
  void *taken[20] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK14QPlatformTheme9themeHintENS_9ThemeHintE")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK14QPlatformTheme8fileIconERK9QFileInfo6QFlagsINS_10IconOptionEE")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK14QPlatformTheme7paletteENS_7PaletteE")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK14QPlatformTheme11colorSchemeEv")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14QPlatformTheme18requestColorSchemeEN2Qt11ColorSchemeE")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK14QPlatformTheme4fontENS_4FontE")) {
      taken[5] = call;
      return true;
    }
#if QT_CONFIG(dbus)
    if (!std::strcmp(key, "_ZNK14QPlatformTheme21createPlatformMenuBarEv")) {
      taken[6] = call;
      return true;
    }
#endif  // QT_CONFIG(dbus)
#if !defined(QT_NO_SYSTEMTRAYICON)
#if QT_CONFIG(dbus) && QT_CONFIG(systemtrayicon)
    if (!std::strcmp(key, "_ZNK14QPlatformTheme28createPlatformSystemTrayIconEv")) {
      taken[7] = call;
      return true;
    }
#endif  // QT_CONFIG(dbus) && QT_CONFIG(systemtrayicon)
#endif  // !defined(QT_NO_SYSTEMTRAYICON)
    if (!std::strcmp(key, "_ZNK14QPlatformTheme22createPlatformMenuItemEv")) {
      taken[8] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK14QPlatformTheme18createPlatformMenuEv")) {
      taken[9] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14QPlatformTheme19showPlatformMenuBarEv")) {
      taken[10] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK14QPlatformTheme23usePlatformNativeDialogENS_10DialogTypeE")) {
      taken[11] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK14QPlatformTheme26createPlatformDialogHelperENS_10DialogTypeE")) {
      taken[12] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK14QPlatformTheme14standardPixmapENS_14StandardPixmapERK6QSizeF")) {
      taken[13] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK14QPlatformTheme16createIconEngineERK7QString")) {
      taken[14] = call;
      return true;
    }
#if QT_CONFIG(shortcut)
    if (!std::strcmp(key, "_ZNK14QPlatformTheme11keyBindingsEN12QKeySequence11StandardKeyE")) {
      taken[15] = call;
      return true;
    }
#endif  // QT_CONFIG(shortcut)
    if (!std::strcmp(key, "_ZNK14QPlatformTheme18standardButtonTextEi")) {
      taken[16] = call;
      return true;
    }
#if QT_CONFIG(shortcut)
    if (!std::strcmp(key, "_ZNK14QPlatformTheme22standardButtonShortcutEi")) {
      taken[17] = call;
      return true;
    }
#endif  // QT_CONFIG(shortcut)
    if (!std::strcmp(key, "_ZNK14QPlatformTheme18contrastPreferenceEv")) {
      taken[18] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK14QPlatformTheme16motionPreferenceEv")) {
      taken[19] = call;
      return true;
    }
    return false;
  }

  //  QVariant QKdeTheme::themeHint(ThemeHint hint) const
  QVariant themeHint(QPlatformTheme::ThemeHint hint) const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQKdeThemeCall0 cuteCall = reinterpret_cast<CuteQKdeThemeCall0>(taken[0]);
      const QVariant * cuteGiven = cuteCall(this, static_cast<int>(hint), &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QKdeTheme::themeHint(hint);
  }

  //  QIcon QKdeTheme::fileIcon(const QFileInfo &fileInfo,
  //      QPlatformTheme::IconOptions iconOptions) const
  QIcon fileIcon(
      const QFileInfo &fileInfo,
      QPlatformTheme::IconOptions iconOptions) const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQKdeThemeCall1 cuteCall = reinterpret_cast<CuteQKdeThemeCall1>(taken[1]);
      const QIcon * cuteGiven = cuteCall(this, &fileInfo, static_cast<int>(iconOptions.toInt()), &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QKdeTheme::fileIcon(fileInfo, iconOptions);
  }

  //  const QPalette *QKdeTheme::palette(Palette type) const
  const QPalette *palette(QPlatformTheme::Palette type) const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQKdeThemeCall2 cuteCall = reinterpret_cast<CuteQKdeThemeCall2>(taken[2]);
      void * cuteGiven = cuteCall(this, static_cast<int>(type), &cuteHandled);
      if (cuteHandled) return static_cast<const QPalette *>(cuteGiven);
    }
    return QKdeTheme::palette(type);
  }

  //  Qt::ColorScheme QKdeTheme::colorScheme() const
  Qt::ColorScheme colorScheme() const override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQKdeThemeCall3 cuteCall = reinterpret_cast<CuteQKdeThemeCall3>(taken[3]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<Qt::ColorScheme>(cuteGiven);
    }
    return QKdeTheme::colorScheme();
  }

  //  void QKdeTheme::requestColorScheme(Qt::ColorScheme scheme)
  void requestColorScheme(Qt::ColorScheme scheme) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQKdeThemeCall4 cuteCall = reinterpret_cast<CuteQKdeThemeCall4>(taken[4]);
      cuteCall(this, static_cast<int>(scheme), &cuteHandled);
      if (cuteHandled) return;
    }
    QKdeTheme::requestColorScheme(scheme);
  }

  //  const QFont *QKdeTheme::font(Font type) const
  const QFont *font(QPlatformTheme::Font type) const override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQKdeThemeCall5 cuteCall = reinterpret_cast<CuteQKdeThemeCall5>(taken[5]);
      void * cuteGiven = cuteCall(this, static_cast<int>(type), &cuteHandled);
      if (cuteHandled) return static_cast<const QFont *>(cuteGiven);
    }
    return QKdeTheme::font(type);
  }

#if QT_CONFIG(dbus)
  //  QPlatformMenuBar *QKdeTheme::createPlatformMenuBar() const
  QPlatformMenuBar *createPlatformMenuBar() const override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQKdeThemeCall6 cuteCall = reinterpret_cast<CuteQKdeThemeCall6>(taken[6]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QPlatformMenuBar *>(cuteGiven);
    }
    return QKdeTheme::createPlatformMenuBar();
  }
#endif  // QT_CONFIG(dbus)

#if !defined(QT_NO_SYSTEMTRAYICON)
#if QT_CONFIG(dbus) && QT_CONFIG(systemtrayicon)
  //  QPlatformSystemTrayIcon *QKdeTheme::createPlatformSystemTrayIcon()
  //      const
  QPlatformSystemTrayIcon *createPlatformSystemTrayIcon() const override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQKdeThemeCall7 cuteCall = reinterpret_cast<CuteQKdeThemeCall7>(taken[7]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QPlatformSystemTrayIcon *>(cuteGiven);
    }
    return QKdeTheme::createPlatformSystemTrayIcon();
  }
#endif  // QT_CONFIG(dbus) && QT_CONFIG(systemtrayicon)
#endif  // !defined(QT_NO_SYSTEMTRAYICON)

  //  QPlatformMenuItem *QPlatformTheme::createPlatformMenuItem() const
  QPlatformMenuItem *createPlatformMenuItem() const override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQKdeThemeCall8 cuteCall = reinterpret_cast<CuteQKdeThemeCall8>(taken[8]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QPlatformMenuItem *>(cuteGiven);
    }
    return QPlatformTheme::createPlatformMenuItem();
  }

  //  QPlatformMenu *QPlatformTheme::createPlatformMenu() const
  QPlatformMenu *createPlatformMenu() const override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQKdeThemeCall9 cuteCall = reinterpret_cast<CuteQKdeThemeCall9>(taken[9]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QPlatformMenu *>(cuteGiven);
    }
    return QPlatformTheme::createPlatformMenu();
  }

  //  void QPlatformTheme::showPlatformMenuBar()
  void showPlatformMenuBar() override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQKdeThemeCall10 cuteCall = reinterpret_cast<CuteQKdeThemeCall10>(taken[10]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QPlatformTheme::showPlatformMenuBar();
  }

  //  bool QPlatformTheme::usePlatformNativeDialog(DialogType type) const
  bool usePlatformNativeDialog(
      QPlatformTheme::DialogType type) const override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQKdeThemeCall11 cuteCall = reinterpret_cast<CuteQKdeThemeCall11>(taken[11]);
      bool cuteGiven = cuteCall(this, static_cast<int>(type), &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QPlatformTheme::usePlatformNativeDialog(type);
  }

  //  QPlatformDialogHelper
  //      *QPlatformTheme::createPlatformDialogHelper(DialogType type)
  //      const
  QPlatformDialogHelper *createPlatformDialogHelper(
      QPlatformTheme::DialogType type) const override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQKdeThemeCall12 cuteCall = reinterpret_cast<CuteQKdeThemeCall12>(taken[12]);
      void * cuteGiven = cuteCall(this, static_cast<int>(type), &cuteHandled);
      if (cuteHandled) return static_cast<QPlatformDialogHelper *>(cuteGiven);
    }
    return QPlatformTheme::createPlatformDialogHelper(type);
  }

  //  QPixmap QPlatformTheme::standardPixmap(StandardPixmap sp, const
  //      QSizeF &size) const
  QPixmap standardPixmap(
      QPlatformTheme::StandardPixmap sp,
      const QSizeF &size) const override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQKdeThemeCall13 cuteCall = reinterpret_cast<CuteQKdeThemeCall13>(taken[13]);
      const QPixmap * cuteGiven = cuteCall(this, static_cast<int>(sp), &size, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QPlatformTheme::standardPixmap(sp, size);
  }

  //  QIconEngine *QPlatformTheme::createIconEngine(const QString
  //      &iconName) const
  QIconEngine *createIconEngine(const QString &iconName) const override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQKdeThemeCall14 cuteCall = reinterpret_cast<CuteQKdeThemeCall14>(taken[14]);
      void * cuteGiven = cuteCall(this, &iconName, &cuteHandled);
      if (cuteHandled) return static_cast<QIconEngine *>(cuteGiven);
    }
    return QPlatformTheme::createIconEngine(iconName);
  }

#if QT_CONFIG(shortcut)
  //  QList<QKeySequence>
  //      QPlatformTheme::keyBindings(QKeySequence::StandardKey key) const
  QList<QKeySequence> keyBindings(
      QKeySequence::StandardKey key) const override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQKdeThemeCall15 cuteCall = reinterpret_cast<CuteQKdeThemeCall15>(taken[15]);
      const QList<QKeySequence> * cuteGiven = cuteCall(this, static_cast<int>(key), &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QPlatformTheme::keyBindings(key);
  }
#endif  // QT_CONFIG(shortcut)

  //  QString QPlatformTheme::standardButtonText(int button) const
  QString standardButtonText(int button) const override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQKdeThemeCall16 cuteCall = reinterpret_cast<CuteQKdeThemeCall16>(taken[16]);
      QString * cuteGiven = cuteCall(this, button, &cuteHandled);
      if (cuteHandled && cuteGiven) {
        QString cuteBack(*cuteGiven);
        delete cuteGiven;
        return cuteBack;
      }
    }
    return QPlatformTheme::standardButtonText(button);
  }

#if QT_CONFIG(shortcut)
  //  QKeySequence QPlatformTheme::standardButtonShortcut(int button) const
  QKeySequence standardButtonShortcut(int button) const override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQKdeThemeCall17 cuteCall = reinterpret_cast<CuteQKdeThemeCall17>(taken[17]);
      const QKeySequence * cuteGiven = cuteCall(this, button, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QPlatformTheme::standardButtonShortcut(button);
  }
#endif  // QT_CONFIG(shortcut)

  //  Qt::ContrastPreference QPlatformTheme::contrastPreference() const
  Qt::ContrastPreference contrastPreference() const override {
    if (taken[18]) {
      int cuteHandled = 0;
      CuteQKdeThemeCall18 cuteCall = reinterpret_cast<CuteQKdeThemeCall18>(taken[18]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<Qt::ContrastPreference>(cuteGiven);
    }
    return QPlatformTheme::contrastPreference();
  }

  //  Qt::MotionPreference QPlatformTheme::motionPreference() const
  Qt::MotionPreference motionPreference() const override {
    if (taken[19]) {
      int cuteHandled = 0;
      CuteQKdeThemeCall19 cuteCall = reinterpret_cast<CuteQKdeThemeCall19>(taken[19]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<Qt::MotionPreference>(cuteGiven);
    }
    return QPlatformTheme::motionPreference();
  }
};

//  QKdeThemePrivate *QKdeTheme::d_func()
extern "C" Q_DECL_EXPORT
QKdeThemePrivate *ritual_ZN9QKdeTheme6d_funcEv(QKdeTheme *self) {
  return self->d_func();
}

//  const QKdeThemePrivate *QKdeTheme::d_func() const
extern "C" Q_DECL_EXPORT
const QKdeThemePrivate *ritual_ZNK9QKdeTheme6d_funcEv(
    const QKdeTheme *self) {
  return self->d_func();
}

//  QKdeTheme::QKdeTheme(const QStringList &kdeDirs, int kdeVersion)
extern "C" Q_DECL_EXPORT
QKdeTheme *ritual_ZN9QKdeThemeC1ERK5QListI7QStringEi(
    const QList<QString> *kdeDirs,
    int kdeVersion) {
  return new CuteQKdeTheme(*kdeDirs, kdeVersion);
}

//  QKdeTheme::~QKdeTheme()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QKdeThemeD1Ev(QKdeTheme *self) {
  delete self;
}

//  QPlatformTheme *QKdeTheme::createKdeTheme()
extern "C" Q_DECL_EXPORT
QPlatformTheme *ritual_ZN9QKdeTheme14createKdeThemeEv() {
  return QKdeTheme::createKdeTheme();
}

//  QVariant QKdeTheme::themeHint(ThemeHint hint) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK9QKdeTheme9themeHintEN14QPlatformTheme9ThemeHintE(
    const QKdeTheme *self,
    QPlatformTheme::ThemeHint hint) {
  return new QVariant(self->themeHint(hint));
}

//  QIcon QKdeTheme::fileIcon(const QFileInfo &fileInfo,
//      QPlatformTheme::IconOptions iconOptions) const
extern "C" Q_DECL_EXPORT
QIcon *ritual_ZNK9QKdeTheme8fileIconERK9QFileInfo6QFlagsIN14QPlatformTheme10IconOptionEE(
    const QKdeTheme *self,
    const QFileInfo *fileInfo,
    int iconOptions) {
  return new QIcon(
      self->fileIcon(
          *fileInfo,
          QFlags<QPlatformTheme::IconOption>::fromInt(iconOptions)));
}

//  const QPalette *QKdeTheme::palette(Palette type) const
extern "C" Q_DECL_EXPORT
const QPalette *ritual_ZNK9QKdeTheme7paletteEN14QPlatformTheme7PaletteE(
    const QKdeTheme *self,
    QPlatformTheme::Palette type) {
  return self->palette(type);
}

//  Qt::ColorScheme QKdeTheme::colorScheme() const
extern "C" Q_DECL_EXPORT
Qt::ColorScheme ritual_ZNK9QKdeTheme11colorSchemeEv(const QKdeTheme *self) {
  return self->colorScheme();
}

//  void QKdeTheme::requestColorScheme(Qt::ColorScheme scheme)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QKdeTheme18requestColorSchemeEN2Qt11ColorSchemeE(
    QKdeTheme *self,
    Qt::ColorScheme scheme) {
  self->requestColorScheme(scheme);
}

//  const QFont *QKdeTheme::font(Font type) const
extern "C" Q_DECL_EXPORT
const QFont *ritual_ZNK9QKdeTheme4fontEN14QPlatformTheme4FontE(
    const QKdeTheme *self,
    QPlatformTheme::Font type) {
  return self->font(type);
}

#if QT_CONFIG(dbus)
//  QPlatformMenuBar *QKdeTheme::createPlatformMenuBar() const
extern "C" Q_DECL_EXPORT
QPlatformMenuBar *ritual_ZNK9QKdeTheme21createPlatformMenuBarEv(
    const QKdeTheme *self) {
  return self->createPlatformMenuBar();
}
#endif  // QT_CONFIG(dbus)

#if QT_CONFIG(dbus) && QT_CONFIG(systemtrayicon)
//  QPlatformSystemTrayIcon *QKdeTheme::createPlatformSystemTrayIcon() const
extern "C" Q_DECL_EXPORT
QPlatformSystemTrayIcon *ritual_ZNK9QKdeTheme28createPlatformSystemTrayIconEv(
    const QKdeTheme *self) {
  return self->createPlatformSystemTrayIcon();
}
#endif  // QT_CONFIG(dbus) && QT_CONFIG(systemtrayicon)

//  a Python function taken by a CuteQKdeTheme, for the function named by the
//      key
extern "C" Q_DECL_EXPORT
bool ritual_take_QKdeTheme(QKdeTheme *self, const char *key, void *call) {
  return static_cast<CuteQKdeTheme *>(self)->take(key, call);
}

//  QVariant QKdeTheme::themeHint(ThemeHint hint) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_own_ZNK9QKdeTheme9themeHintEN14QPlatformTheme9ThemeHintE(
    const QKdeTheme *self,
    QPlatformTheme::ThemeHint hint) {
  return new QVariant(self->QKdeTheme::themeHint(hint));
}

//  QIcon QKdeTheme::fileIcon(const QFileInfo &fileInfo,
//      QPlatformTheme::IconOptions iconOptions) const
extern "C" Q_DECL_EXPORT
QIcon *ritual_own_ZNK9QKdeTheme8fileIconERK9QFileInfo6QFlagsIN14QPlatformTheme10IconOptionEE(
    const QKdeTheme *self,
    const QFileInfo *fileInfo,
    int iconOptions) {
  return new QIcon(
      self->QKdeTheme::fileIcon(
          *fileInfo,
          QFlags<QPlatformTheme::IconOption>::fromInt(iconOptions)));
}

//  const QPalette *QKdeTheme::palette(Palette type) const
extern "C" Q_DECL_EXPORT
const QPalette *ritual_own_ZNK9QKdeTheme7paletteEN14QPlatformTheme7PaletteE(
    const QKdeTheme *self,
    QPlatformTheme::Palette type) {
  return self->QKdeTheme::palette(type);
}

//  Qt::ColorScheme QKdeTheme::colorScheme() const
extern "C" Q_DECL_EXPORT
Qt::ColorScheme ritual_own_ZNK9QKdeTheme11colorSchemeEv(
    const QKdeTheme *self) {
  return self->QKdeTheme::colorScheme();
}

//  void QKdeTheme::requestColorScheme(Qt::ColorScheme scheme)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN9QKdeTheme18requestColorSchemeEN2Qt11ColorSchemeE(
    QKdeTheme *self,
    Qt::ColorScheme scheme) {
  self->QKdeTheme::requestColorScheme(scheme);
}

//  const QFont *QKdeTheme::font(Font type) const
extern "C" Q_DECL_EXPORT
const QFont *ritual_own_ZNK9QKdeTheme4fontEN14QPlatformTheme4FontE(
    const QKdeTheme *self,
    QPlatformTheme::Font type) {
  return self->QKdeTheme::font(type);
}

#if QT_CONFIG(dbus)
//  QPlatformMenuBar *QKdeTheme::createPlatformMenuBar() const
extern "C" Q_DECL_EXPORT
QPlatformMenuBar *ritual_own_ZNK9QKdeTheme21createPlatformMenuBarEv(
    const QKdeTheme *self) {
  return self->QKdeTheme::createPlatformMenuBar();
}
#endif  // QT_CONFIG(dbus)

#if QT_CONFIG(dbus) && QT_CONFIG(systemtrayicon)
//  QPlatformSystemTrayIcon *QKdeTheme::createPlatformSystemTrayIcon() const
extern "C" Q_DECL_EXPORT
QPlatformSystemTrayIcon *ritual_own_ZNK9QKdeTheme28createPlatformSystemTrayIconEv(
    const QKdeTheme *self) {
  return self->QKdeTheme::createPlatformSystemTrayIcon();
}
#endif  // QT_CONFIG(dbus) && QT_CONFIG(systemtrayicon)

#endif  // defined(Q_OS_UNIX) && QT_CONFIG(settings) && QT_CONFIG(dbus) && (QT_CONFIG(xcb) || QT_CONFIG(wayland))

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if defined(Q_OS_UNIX) && QT_CONFIG(settings) && QT_CONFIG(dbus) && (QT_CONFIG(xcb) || QT_CONFIG(wayland))

//  the QMetaType of QKdeTheme, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QKdeTheme() {
  return new QMetaType(QMetaType::fromType<QKdeTheme>());
}

#endif  // defined(Q_OS_UNIX) && QT_CONFIG(settings) && QT_CONFIG(dbus) && (QT_CONFIG(xcb) || QT_CONFIG(wayland))
