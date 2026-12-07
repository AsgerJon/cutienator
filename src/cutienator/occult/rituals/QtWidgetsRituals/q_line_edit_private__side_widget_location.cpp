//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/6.12.0/QtWidgets/private/qlineedit_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtWidgets/qtwidgetsglobal.h>
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#if QT_CONFIG(lineedit)
#if QT_CONFIG(lineedit)
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#include <QtWidgets/QtWidgets>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/private/qlineedit_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  bool QLineEditPrivate::SideWidgetLocation::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK16QLineEditPrivate18SideWidgetLocation7isValidEv(
    const QLineEditPrivate::SideWidgetLocation *self) {
  return self->isValid();
}

//  QLineEditPrivate::SideWidgetLocation::SideWidgetLocation()
extern "C" Q_DECL_EXPORT
QLineEditPrivate::SideWidgetLocation *ritual_ZN16QLineEditPrivate18SideWidgetLocationC1Ev() {
  return new QLineEditPrivate::SideWidgetLocation();
}

//  reads the data member QLineEdit::ActionPosition
//      QLineEditPrivate::SideWidgetLocation::position
extern "C" Q_DECL_EXPORT
QLineEdit::ActionPosition ritual_get_16QLineEditPrivate18SideWidgetLocation8position(
    QLineEditPrivate::SideWidgetLocation *self) {
  return self->position;
}

//  writes the data member QLineEdit::ActionPosition
//      QLineEditPrivate::SideWidgetLocation::position
extern "C" Q_DECL_EXPORT
void ritual_set_16QLineEditPrivate18SideWidgetLocation8position(
    QLineEditPrivate::SideWidgetLocation *self,
    QLineEdit::ActionPosition value) {
  self->position = value;
}

//  reads the data member int QLineEditPrivate::SideWidgetLocation::index
extern "C" Q_DECL_EXPORT
int ritual_get_16QLineEditPrivate18SideWidgetLocation5index(
    QLineEditPrivate::SideWidgetLocation *self) {
  return self->index;
}

//  writes the data member int QLineEditPrivate::SideWidgetLocation::index
extern "C" Q_DECL_EXPORT
void ritual_set_16QLineEditPrivate18SideWidgetLocation5index(
    QLineEditPrivate::SideWidgetLocation *self,
    int value) {
  self->index = value;
}

#endif  // QT_CONFIG(lineedit)
#endif  // QT_CONFIG(lineedit)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(lineedit)
#if QT_CONFIG(lineedit)

//  QLineEditPrivate::SideWidgetLocation::~SideWidgetLocation()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QLineEditPrivate18SideWidgetLocationD1Ev(
    QLineEditPrivate::SideWidgetLocation *self) {
  delete self;
}

#endif  // QT_CONFIG(lineedit)
#endif  // QT_CONFIG(lineedit)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(lineedit)
#if QT_CONFIG(lineedit)

//  the QMetaType of QLineEditPrivate::SideWidgetLocation, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QLineEditPrivate_SideWidgetLocation() {
  return new QMetaType(QMetaType::fromType<QLineEditPrivate::SideWidgetLocation>());
}

#endif  // QT_CONFIG(lineedit)
#endif  // QT_CONFIG(lineedit)
