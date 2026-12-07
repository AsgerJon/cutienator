//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/qwhatsthis.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/qtguiglobal.h>
#include <QtWidgets/qtwidgetsglobal.h>
#if QT_CONFIG(whatsthis)
#if QT_CONFIG(whatsthis)
#include <QtWidgets/qwhatsthis.h>
#include <QtCore/qpoint.h>
#include <QtCore/qstring.h>

//  void QWhatsThis::enterWhatsThisMode()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QWhatsThis18enterWhatsThisModeEv() {
  QWhatsThis::enterWhatsThisMode();
}

//  bool QWhatsThis::inWhatsThisMode()
extern "C" Q_DECL_EXPORT
bool ritual_ZN10QWhatsThis15inWhatsThisModeEv() {
  return QWhatsThis::inWhatsThisMode();
}

//  void QWhatsThis::leaveWhatsThisMode()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QWhatsThis18leaveWhatsThisModeEv() {
  QWhatsThis::leaveWhatsThisMode();
}

//  void QWhatsThis::showText(const QPoint &pos, const QString &text, QWidget
//      *w)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QWhatsThis8showTextERK6QPointRK7QStringP7QWidget(
    const QPoint *pos,
    const QString *text,
    QWidget *w) {
  QWhatsThis::showText(*pos, *text, w);
}

//  void QWhatsThis::hideText()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QWhatsThis8hideTextEv() {
  QWhatsThis::hideText();
}

#if QT_CONFIG(action)
//  QAction *QWhatsThis::createAction(QObject *parent)
extern "C" Q_DECL_EXPORT
QAction *ritual_ZN10QWhatsThis12createActionEP7QObject(QObject *parent) {
  return QWhatsThis::createAction(parent);
}
#endif  // QT_CONFIG(action)

//  QWhatsThis::~QWhatsThis()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QWhatsThisD1Ev(QWhatsThis *self) {
  delete self;
}

#endif  // QT_CONFIG(whatsthis)
#endif  // QT_CONFIG(whatsthis)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(whatsthis)
#if QT_CONFIG(whatsthis)

//  QWhatsThis::QWhatsThis(const QWhatsThis &other)
extern "C" Q_DECL_EXPORT
QWhatsThis *ritual_ZN10QWhatsThisC1ERKS_(const QWhatsThis *other) {
  return new QWhatsThis(*other);
}

#endif  // QT_CONFIG(whatsthis)
#endif  // QT_CONFIG(whatsthis)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(whatsthis)
#if QT_CONFIG(whatsthis)

//  the QMetaType of QWhatsThis, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QWhatsThis() {
  return new QMetaType(QMetaType::fromType<QWhatsThis>());
}

#endif  // QT_CONFIG(whatsthis)
#endif  // QT_CONFIG(whatsthis)
