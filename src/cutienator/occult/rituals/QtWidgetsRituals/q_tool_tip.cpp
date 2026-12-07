//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/qtooltip.h, Qt 6.12.0. Changes made here are lost.
#include <QtWidgets/qtwidgetsglobal.h>
#if QT_CONFIG(tooltip)
#if QT_CONFIG(tooltip)
#include <QtWidgets/qtooltip.h>
#include <QtCore/qpoint.h>
#include <QtCore/qstring.h>
#include <QtCore/qrect.h>
#include <QtGui/qpalette.h>
#include <QtGui/qfont.h>

//  void QToolTip::showText(const QPoint &pos, const QString &text, QWidget
//      *w, const QRect &rect, int msecShowTime)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QToolTip8showTextERK6QPointRK7QStringP7QWidgetRK5QRecti(
    const QPoint *pos,
    const QString *text,
    QWidget *w,
    const QRect *rect,
    int msecShowTime) {
  QToolTip::showText(*pos, *text, w, *rect, msecShowTime);
}

//  void QToolTip::hideText()
extern "C" Q_DECL_EXPORT
void ritual_ZN8QToolTip8hideTextEv() {
  QToolTip::hideText();
}

//  bool QToolTip::isVisible()
extern "C" Q_DECL_EXPORT
bool ritual_ZN8QToolTip9isVisibleEv() {
  return QToolTip::isVisible();
}

//  QString QToolTip::text()
extern "C" Q_DECL_EXPORT
QString *ritual_ZN8QToolTip4textEv() {
  return new QString(QToolTip::text());
}

//  QPalette QToolTip::palette()
extern "C" Q_DECL_EXPORT
QPalette *ritual_ZN8QToolTip7paletteEv() {
  return new QPalette(QToolTip::palette());
}

//  void QToolTip::setPalette(const QPalette &a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QToolTip10setPaletteERK8QPalette(const QPalette *a0) {
  QToolTip::setPalette(*a0);
}

//  QFont QToolTip::font()
extern "C" Q_DECL_EXPORT
QFont *ritual_ZN8QToolTip4fontEv() {
  return new QFont(QToolTip::font());
}

//  void QToolTip::setFont(const QFont &a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QToolTip7setFontERK5QFont(const QFont *a0) {
  QToolTip::setFont(*a0);
}

//  QToolTip::~QToolTip()
extern "C" Q_DECL_EXPORT
void ritual_ZN8QToolTipD1Ev(QToolTip *self) {
  delete self;
}

#endif  // QT_CONFIG(tooltip)
#endif  // QT_CONFIG(tooltip)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(tooltip)
#if QT_CONFIG(tooltip)

//  QToolTip::QToolTip(const QToolTip &other)
extern "C" Q_DECL_EXPORT
QToolTip *ritual_ZN8QToolTipC1ERKS_(const QToolTip *other) {
  return new QToolTip(*other);
}

#endif  // QT_CONFIG(tooltip)
#endif  // QT_CONFIG(tooltip)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(tooltip)
#if QT_CONFIG(tooltip)

//  the QMetaType of QToolTip, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QToolTip() {
  return new QMetaType(QMetaType::fromType<QToolTip>());
}

#endif  // QT_CONFIG(tooltip)
#endif  // QT_CONFIG(tooltip)
