//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/qstyleoption.h, Qt 6.12.0. Changes made here are lost.
#include <QtWidgets/qstyleoption.h>

//  QStyleOptionTitleBar::QStyleOptionTitleBar()
extern "C" Q_DECL_EXPORT
QStyleOptionTitleBar *ritual_ZN20QStyleOptionTitleBarC1Ev() {
  return new QStyleOptionTitleBar();
}

//  QStyleOptionTitleBar::QStyleOptionTitleBar(const QStyleOptionTitleBar
//      &other)
extern "C" Q_DECL_EXPORT
QStyleOptionTitleBar *ritual_ZN20QStyleOptionTitleBarC1ERKS_(
    const QStyleOptionTitleBar *other) {
  return new QStyleOptionTitleBar(*other);
}

//  QStyleOptionTitleBar &QStyleOptionTitleBar::operator=(const
//      QStyleOptionTitleBar &a0)
extern "C" Q_DECL_EXPORT
QStyleOptionTitleBar *ritual_ZN20QStyleOptionTitleBaraSERKS_(
    QStyleOptionTitleBar *self,
    const QStyleOptionTitleBar *a0) {
  return &(self->operator=(*a0));
}

//  QStyleOptionTitleBar::QStyleOptionTitleBar(int version)
extern "C" Q_DECL_EXPORT
QStyleOptionTitleBar *ritual_ZN20QStyleOptionTitleBarC1Ei(int version) {
  return new QStyleOptionTitleBar(version);
}

//  QStyleOptionTitleBar::~QStyleOptionTitleBar()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QStyleOptionTitleBarD1Ev(QStyleOptionTitleBar *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>
#include <QtGui/qicon.h>

//  reads the data member QString QStyleOptionTitleBar::text
extern "C" Q_DECL_EXPORT
QString *ritual_get_20QStyleOptionTitleBar4text(QStyleOptionTitleBar *self) {
  return new QString(self->text);
}

//  writes the data member QString QStyleOptionTitleBar::text
extern "C" Q_DECL_EXPORT
void ritual_set_20QStyleOptionTitleBar4text(
    QStyleOptionTitleBar *self,
    const QString *value) {
  self->text = *value;
}

//  reads the data member QIcon QStyleOptionTitleBar::icon
extern "C" Q_DECL_EXPORT
QIcon *ritual_get_20QStyleOptionTitleBar4icon(QStyleOptionTitleBar *self) {
  return &self->icon;
}

//  writes the data member QIcon QStyleOptionTitleBar::icon
extern "C" Q_DECL_EXPORT
void ritual_set_20QStyleOptionTitleBar4icon(
    QStyleOptionTitleBar *self,
    const QIcon *value) {
  self->icon = *value;
}

//  reads the data member int QStyleOptionTitleBar::titleBarState
extern "C" Q_DECL_EXPORT
int ritual_get_20QStyleOptionTitleBar13titleBarState(
    QStyleOptionTitleBar *self) {
  return self->titleBarState;
}

//  writes the data member int QStyleOptionTitleBar::titleBarState
extern "C" Q_DECL_EXPORT
void ritual_set_20QStyleOptionTitleBar13titleBarState(
    QStyleOptionTitleBar *self,
    int value) {
  self->titleBarState = value;
}

//  reads the data member Qt::WindowFlags QStyleOptionTitleBar::titleBarFlags
extern "C" Q_DECL_EXPORT
int ritual_get_20QStyleOptionTitleBar13titleBarFlags(
    QStyleOptionTitleBar *self) {
  return static_cast<int>(self->titleBarFlags.toInt());
}

//  writes the data member Qt::WindowFlags
//      QStyleOptionTitleBar::titleBarFlags
extern "C" Q_DECL_EXPORT
void ritual_set_20QStyleOptionTitleBar13titleBarFlags(
    QStyleOptionTitleBar *self,
    int value) {
  self->titleBarFlags = QFlags<Qt::WindowType>::fromInt(value);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QStyleOptionTitleBar, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QStyleOptionTitleBar() {
  return new QMetaType(QMetaType::fromType<QStyleOptionTitleBar>());
}
