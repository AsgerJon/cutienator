//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/6.12.0/QtWidgets/private/qcommonstyle_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtCore/qglobal.h>
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#include <QtWidgets/qcommonstyle.h>
#include <QtWidgets/QtWidgets>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/private/qcommonstyle_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtGui/qtextoption.h>
#include <QtGui/qfont.h>
#include <QtCore/qrect.h>
#include <QtCore/qsize.h>
#include <QtWidgets/qstyleoption.h>
#include <QtGui/qicon.h>
#include <cstring>
#include <QtGui/QIcon>
#include <QtWidgets/QCommonStyle>

//  A QCommonStylePrivate that Python can take functions over in. Every QCommonStylePrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(tabbar)
typedef void (*CuteQCommonStylePrivateCall0)(const void *, const QStyleOptionTab *, const QWidget *, QRect *, QRect *, int *);
#endif  // QT_CONFIG(tabbar)
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQCommonStylePrivateCall1)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQCommonStylePrivate : public QCommonStylePrivate {
public:
  using QCommonStylePrivate::QCommonStylePrivate;
  void *taken[2] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(tabbar)
    if (!std::strcmp(key, "_ZNK19QCommonStylePrivate9tabLayoutEPK15QStyleOptionTabPK7QWidgetP5QRectS7_")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(tabbar)
#if !defined(QT_NO_DEBUG_STREAM)
    if (!std::strcmp(key, "_ZNK14QObjectPrivate18writeToDebugStreamER6QDebug")) {
      taken[1] = call;
      return true;
    }
#endif  // !defined(QT_NO_DEBUG_STREAM)
    return false;
  }

#if QT_CONFIG(tabbar)
  //  void QCommonStylePrivate::tabLayout(const QStyleOptionTab *opt, const
  //      QWidget *widget, QRect *textRect, QRect *pixmapRect) const
  void tabLayout(
      const QStyleOptionTab *opt,
      const QWidget *widget,
      QRect *textRect,
      QRect *pixmapRect) const override {
    if (taken[0]) {
      int handled = 0;
      CuteQCommonStylePrivateCall0 call = reinterpret_cast<CuteQCommonStylePrivateCall0>(taken[0]);
      call(this, opt, widget, textRect, pixmapRect, &handled);
      if (handled) return;
    }
    QCommonStylePrivate::tabLayout(opt, widget, textRect, pixmapRect);
  }
#endif  // QT_CONFIG(tabbar)

#if !defined(QT_NO_DEBUG_STREAM)
  //  void QObjectPrivate::writeToDebugStream(QDebug &a0) const
  void writeToDebugStream(QDebug &a0) const override {
    if (taken[1]) {
      int handled = 0;
      CuteQCommonStylePrivateCall1 call = reinterpret_cast<CuteQCommonStylePrivateCall1>(taken[1]);
      call(this, &a0, &handled);
      if (handled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QCommonStyle *QCommonStylePrivate::q_func()
extern "C" Q_DECL_EXPORT
QCommonStyle *ritual_ZN19QCommonStylePrivate6q_funcEv(
    QCommonStylePrivate *self) {
  return self->q_func();
}

//  const QCommonStyle *QCommonStylePrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QCommonStyle *ritual_ZNK19QCommonStylePrivate6q_funcEv(
    const QCommonStylePrivate *self) {
  return self->q_func();
}

//  QCommonStylePrivate::QCommonStylePrivate()
extern "C" Q_DECL_EXPORT
QCommonStylePrivate *ritual_ZN19QCommonStylePrivateC1Ev() {
  return new CuteQCommonStylePrivate();
}

//  QCommonStylePrivate::~QCommonStylePrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QCommonStylePrivateD1Ev(QCommonStylePrivate *self) {
  delete self;
}

//  QString QCommonStylePrivate::calculateElidedText(const QString &text,
//      const QTextOption &textOption, const QFont &font, const QRect
//      &textRect, const Qt::Alignment valign, Qt::TextElideMode
//      textElideMode, int flags, bool lastVisibleLineShouldBeElided, QPointF
//      *paintStartPosition) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK19QCommonStylePrivate19calculateElidedTextERK7QStringRK11QTextOptionRK5QFontRK5QRect6QFlagsIN2Qt13AlignmentFlagEENSD_13TextElideModeEibP7QPointF(
    const QCommonStylePrivate *self,
    const QString *text,
    const QTextOption *textOption,
    const QFont *font,
    const QRect *textRect,
    int valign,
    Qt::TextElideMode textElideMode,
    int flags,
    bool lastVisibleLineShouldBeElided,
    QPointF *paintStartPosition) {
  return new QString(
      self->calculateElidedText(
          *text,
          *textOption,
          *font,
          *textRect,
          QFlags<Qt::AlignmentFlag>::fromInt(valign),
          textElideMode,
          flags,
          lastVisibleLineShouldBeElided,
          paintStartPosition));
}

#if QT_CONFIG(itemviews)
//  void QCommonStylePrivate::viewItemDrawText(QPainter *p, const
//      QStyleOptionViewItem *option, const QRect &rect) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK19QCommonStylePrivate16viewItemDrawTextEP8QPainterPK20QStyleOptionViewItemRK5QRect(
    const QCommonStylePrivate *self,
    QPainter *p,
    const QStyleOptionViewItem *option,
    const QRect *rect) {
  self->viewItemDrawText(p, option, *rect);
}
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
//  void QCommonStylePrivate::viewItemLayout(const QStyleOptionViewItem *opt,
//      QRect *checkRect, QRect *pixmapRect, QRect *textRect, bool sizehint)
//      const
extern "C" Q_DECL_EXPORT
void ritual_ZNK19QCommonStylePrivate14viewItemLayoutEPK20QStyleOptionViewItemP5QRectS4_S4_b(
    const QCommonStylePrivate *self,
    const QStyleOptionViewItem *opt,
    QRect *checkRect,
    QRect *pixmapRect,
    QRect *textRect,
    bool sizehint) {
  self->viewItemLayout(opt, checkRect, pixmapRect, textRect, sizehint);
}
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
//  QSize QCommonStylePrivate::viewItemSize(const QStyleOptionViewItem
//      *option, int role) const
extern "C" Q_DECL_EXPORT
QSize *ritual_ZNK19QCommonStylePrivate12viewItemSizeEPK20QStyleOptionViewItemi(
    const QCommonStylePrivate *self,
    const QStyleOptionViewItem *option,
    int role) {
  return new QSize(self->viewItemSize(option, role));
}
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
//  bool QCommonStylePrivate::isViewItemCached(const QStyleOptionViewItem
//      &option) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK19QCommonStylePrivate16isViewItemCachedERK20QStyleOptionViewItem(
    const QCommonStylePrivate *self,
    const QStyleOptionViewItem *option) {
  return self->isViewItemCached(*option);
}
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(toolbutton)
//  QString QCommonStylePrivate::toolButtonElideText(const
//      QStyleOptionToolButton *toolbutton, const QRect &textRect, int flags)
//      const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK19QCommonStylePrivate19toolButtonElideTextEPK22QStyleOptionToolButtonRK5QRecti(
    const QCommonStylePrivate *self,
    const QStyleOptionToolButton *toolbutton,
    const QRect *textRect,
    int flags) {
  return new QString(
      self->toolButtonElideText(
          toolbutton,
          *textRect,
          flags));
}
#endif  // QT_CONFIG(toolbutton)

#if QT_CONFIG(tabbar)
//  void QCommonStylePrivate::tabLayout(const QStyleOptionTab *opt, const
//      QWidget *widget, QRect *textRect, QRect *pixmapRect) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK19QCommonStylePrivate9tabLayoutEPK15QStyleOptionTabPK7QWidgetP5QRectS7_(
    const QCommonStylePrivate *self,
    const QStyleOptionTab *opt,
    const QWidget *widget,
    QRect *textRect,
    QRect *pixmapRect) {
  self->tabLayout(opt, widget, textRect, pixmapRect);
}
#endif  // QT_CONFIG(tabbar)

#if QT_CONFIG(animation)
//  QStyleAnimation *QCommonStylePrivate::animation(const QObject *target)
//      const
extern "C" Q_DECL_EXPORT
QStyleAnimation *ritual_ZNK19QCommonStylePrivate9animationEPK7QObject(
    const QCommonStylePrivate *self,
    const QObject *target) {
  return self->animation(target);
}
#endif  // QT_CONFIG(animation)

#if QT_CONFIG(animation)
//  void QCommonStylePrivate::startAnimation(QStyleAnimation *animation)
//      const
extern "C" Q_DECL_EXPORT
void ritual_ZNK19QCommonStylePrivate14startAnimationEP15QStyleAnimation(
    const QCommonStylePrivate *self,
    QStyleAnimation *animation) {
  self->startAnimation(animation);
}
#endif  // QT_CONFIG(animation)

#if QT_CONFIG(animation)
//  void QCommonStylePrivate::stopAnimation(const QObject *target) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK19QCommonStylePrivate13stopAnimationEPK7QObject(
    const QCommonStylePrivate *self,
    const QObject *target) {
  self->stopAnimation(target);
}
#endif  // QT_CONFIG(animation)

#if QT_CONFIG(animation)
//  void QCommonStylePrivate::removeAnimation(const QObject *target) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK19QCommonStylePrivate15removeAnimationEPK7QObject(
    const QCommonStylePrivate *self,
    const QObject *target) {
  self->removeAnimation(target);
}
#endif  // QT_CONFIG(animation)

//  QIcon
//      QCommonStylePrivate::iconFromWindowsTheme(QCommonStyle::StandardPixma
//      p standardIcon, const QStyleOption *option, const QWidget *widget)
//      const
extern "C" Q_DECL_EXPORT
QIcon *ritual_ZNK19QCommonStylePrivate20iconFromWindowsThemeEN6QStyle14StandardPixmapEPK12QStyleOptionPK7QWidget(
    const QCommonStylePrivate *self,
    const QCommonStyle::StandardPixmap *standardIcon,
    const QStyleOption *option,
    const QWidget *widget) {
  return new QIcon(
      self->iconFromWindowsTheme(
          *standardIcon,
          option,
          widget));
}

//  QIcon QCommonStylePrivate::iconFromMacTheme(QCommonStyle::StandardPixmap
//      standardIcon, const QStyleOption *option, const QWidget *widget)
//      const
extern "C" Q_DECL_EXPORT
QIcon *ritual_ZNK19QCommonStylePrivate16iconFromMacThemeEN6QStyle14StandardPixmapEPK12QStyleOptionPK7QWidget(
    const QCommonStylePrivate *self,
    const QCommonStyle::StandardPixmap *standardIcon,
    const QStyleOption *option,
    const QWidget *widget) {
  return new QIcon(self->iconFromMacTheme(*standardIcon, option, widget));
}

//  QIcon QCommonStylePrivate::iconFromApplicationTheme(QCommonStyle::Standar
//      dPixmap standardIcon, const QStyleOption *option, const QWidget
//      *widget) const
extern "C" Q_DECL_EXPORT
QIcon *ritual_ZNK19QCommonStylePrivate24iconFromApplicationThemeEN6QStyle14StandardPixmapEPK12QStyleOptionPK7QWidget(
    const QCommonStylePrivate *self,
    const QCommonStyle::StandardPixmap *standardIcon,
    const QStyleOption *option,
    const QWidget *widget) {
  return new QIcon(
      self->iconFromApplicationTheme(
          *standardIcon,
          option,
          widget));
}

//  QIcon
//      QCommonStylePrivate::iconFromResourceTheme(QCommonStyle::StandardPixm
//      ap standardIcon, const QStyleOption *option, const QWidget *widget)
//      const
extern "C" Q_DECL_EXPORT
QIcon *ritual_ZNK19QCommonStylePrivate21iconFromResourceThemeEN6QStyle14StandardPixmapEPK12QStyleOptionPK7QWidget(
    const QCommonStylePrivate *self,
    const QCommonStyle::StandardPixmap *standardIcon,
    const QStyleOption *option,
    const QWidget *widget) {
  return new QIcon(
      self->iconFromResourceTheme(
          *standardIcon,
          option,
          widget));
}

//  bool QCommonStylePrivate::rtl(const QStyleOption *option)
extern "C" Q_DECL_EXPORT
bool ritual_ZN19QCommonStylePrivate3rtlEPK12QStyleOption(
    const QStyleOption *option) {
  return QCommonStylePrivate::rtl(option);
}

//  a Python function taken by a CuteQCommonStylePrivate, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QCommonStylePrivate(
    QCommonStylePrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQCommonStylePrivate *>(self)->take(key, call);
}

#if QT_CONFIG(tabbar)
//  void QCommonStylePrivate::tabLayout(const QStyleOptionTab *opt, const
//      QWidget *widget, QRect *textRect, QRect *pixmapRect) const
extern "C" Q_DECL_EXPORT
void ritual_own_ZNK19QCommonStylePrivate9tabLayoutEPK15QStyleOptionTabPK7QWidgetP5QRectS7_(
    const QCommonStylePrivate *self,
    const QStyleOptionTab *opt,
    const QWidget *widget,
    QRect *textRect,
    QRect *pixmapRect) {
  self->QCommonStylePrivate::tabLayout(opt, widget, textRect, pixmapRect);
}
#endif  // QT_CONFIG(tabbar)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(itemviews)
//  reads the data member QRect QCommonStylePrivate::decorationRect
extern "C" Q_DECL_EXPORT
QRect *ritual_get_19QCommonStylePrivate14decorationRect(
    QCommonStylePrivate *self) {
  return &self->decorationRect;
}
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
//  writes the data member QRect QCommonStylePrivate::decorationRect
extern "C" Q_DECL_EXPORT
void ritual_set_19QCommonStylePrivate14decorationRect(
    QCommonStylePrivate *self,
    const QRect *value) {
  self->decorationRect = *value;
}
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
//  reads the data member QRect QCommonStylePrivate::displayRect
extern "C" Q_DECL_EXPORT
QRect *ritual_get_19QCommonStylePrivate11displayRect(
    QCommonStylePrivate *self) {
  return &self->displayRect;
}
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
//  writes the data member QRect QCommonStylePrivate::displayRect
extern "C" Q_DECL_EXPORT
void ritual_set_19QCommonStylePrivate11displayRect(
    QCommonStylePrivate *self,
    const QRect *value) {
  self->displayRect = *value;
}
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
//  reads the data member QRect QCommonStylePrivate::checkRect
extern "C" Q_DECL_EXPORT
QRect *ritual_get_19QCommonStylePrivate9checkRect(
    QCommonStylePrivate *self) {
  return &self->checkRect;
}
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
//  writes the data member QRect QCommonStylePrivate::checkRect
extern "C" Q_DECL_EXPORT
void ritual_set_19QCommonStylePrivate9checkRect(
    QCommonStylePrivate *self,
    const QRect *value) {
  self->checkRect = *value;
}
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
//  reads the data member QStyleOptionViewItem *
//      QCommonStylePrivate::cachedOption
extern "C" Q_DECL_EXPORT
QStyleOptionViewItem *ritual_get_19QCommonStylePrivate12cachedOption(
    QCommonStylePrivate *self) {
  return self->cachedOption;
}
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
//  writes the data member QStyleOptionViewItem *
//      QCommonStylePrivate::cachedOption
extern "C" Q_DECL_EXPORT
void ritual_set_19QCommonStylePrivate12cachedOption(
    QCommonStylePrivate *self,
    QStyleOptionViewItem *value) {
  self->cachedOption = value;
}
#endif  // QT_CONFIG(itemviews)

//  reads the data member QIcon QCommonStylePrivate::tabBarcloseButtonIcon
extern "C" Q_DECL_EXPORT
QIcon *ritual_get_19QCommonStylePrivate21tabBarcloseButtonIcon(
    QCommonStylePrivate *self) {
  return &self->tabBarcloseButtonIcon;
}

//  writes the data member QIcon QCommonStylePrivate::tabBarcloseButtonIcon
extern "C" Q_DECL_EXPORT
void ritual_set_19QCommonStylePrivate21tabBarcloseButtonIcon(
    QCommonStylePrivate *self,
    const QIcon *value) {
  self->tabBarcloseButtonIcon = *value;
}

//  reads the data member int QCommonStylePrivate::animationFps
extern "C" Q_DECL_EXPORT
int ritual_get_19QCommonStylePrivate12animationFps(
    QCommonStylePrivate *self) {
  return self->animationFps;
}

//  writes the data member int QCommonStylePrivate::animationFps
extern "C" Q_DECL_EXPORT
void ritual_set_19QCommonStylePrivate12animationFps(
    QCommonStylePrivate *self,
    int value) {
  self->animationFps = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QCommonStylePrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QCommonStylePrivate() {
  return new QMetaType(QMetaType::fromType<QCommonStylePrivate>());
}
