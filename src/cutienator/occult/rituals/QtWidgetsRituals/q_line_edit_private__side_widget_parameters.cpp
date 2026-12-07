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

//  QLineEditPrivate::SideWidgetParameters::~SideWidgetParameters()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QLineEditPrivate20SideWidgetParametersD1Ev(
    QLineEditPrivate::SideWidgetParameters *self) {
  delete self;
}

#endif  // QT_CONFIG(lineedit)
#endif  // QT_CONFIG(lineedit)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(lineedit)
#if QT_CONFIG(lineedit)

//  QLineEditPrivate::SideWidgetParameters::SideWidgetParameters()
extern "C" Q_DECL_EXPORT
QLineEditPrivate::SideWidgetParameters *ritual_ZN16QLineEditPrivate20SideWidgetParametersC1Ev() {
  return new QLineEditPrivate::SideWidgetParameters();
}

//  QLineEditPrivate::SideWidgetParameters::SideWidgetParameters(const
//      QLineEditPrivate::SideWidgetParameters &other)
extern "C" Q_DECL_EXPORT
QLineEditPrivate::SideWidgetParameters *ritual_ZN16QLineEditPrivate20SideWidgetParametersC1ERKS0_(
    const QLineEditPrivate::SideWidgetParameters *other) {
  return new QLineEditPrivate::SideWidgetParameters(*other);
}

//  reads the data member int
//      QLineEditPrivate::SideWidgetParameters::iconSize
extern "C" Q_DECL_EXPORT
int ritual_get_16QLineEditPrivate20SideWidgetParameters8iconSize(
    QLineEditPrivate::SideWidgetParameters *self) {
  return self->iconSize;
}

//  writes the data member int
//      QLineEditPrivate::SideWidgetParameters::iconSize
extern "C" Q_DECL_EXPORT
void ritual_set_16QLineEditPrivate20SideWidgetParameters8iconSize(
    QLineEditPrivate::SideWidgetParameters *self,
    int value) {
  self->iconSize = value;
}

//  reads the data member int
//      QLineEditPrivate::SideWidgetParameters::widgetWidth
extern "C" Q_DECL_EXPORT
int ritual_get_16QLineEditPrivate20SideWidgetParameters11widgetWidth(
    QLineEditPrivate::SideWidgetParameters *self) {
  return self->widgetWidth;
}

//  writes the data member int
//      QLineEditPrivate::SideWidgetParameters::widgetWidth
extern "C" Q_DECL_EXPORT
void ritual_set_16QLineEditPrivate20SideWidgetParameters11widgetWidth(
    QLineEditPrivate::SideWidgetParameters *self,
    int value) {
  self->widgetWidth = value;
}

//  reads the data member int
//      QLineEditPrivate::SideWidgetParameters::widgetHeight
extern "C" Q_DECL_EXPORT
int ritual_get_16QLineEditPrivate20SideWidgetParameters12widgetHeight(
    QLineEditPrivate::SideWidgetParameters *self) {
  return self->widgetHeight;
}

//  writes the data member int
//      QLineEditPrivate::SideWidgetParameters::widgetHeight
extern "C" Q_DECL_EXPORT
void ritual_set_16QLineEditPrivate20SideWidgetParameters12widgetHeight(
    QLineEditPrivate::SideWidgetParameters *self,
    int value) {
  self->widgetHeight = value;
}

//  reads the data member int QLineEditPrivate::SideWidgetParameters::margin
extern "C" Q_DECL_EXPORT
int ritual_get_16QLineEditPrivate20SideWidgetParameters6margin(
    QLineEditPrivate::SideWidgetParameters *self) {
  return self->margin;
}

//  writes the data member int QLineEditPrivate::SideWidgetParameters::margin
extern "C" Q_DECL_EXPORT
void ritual_set_16QLineEditPrivate20SideWidgetParameters6margin(
    QLineEditPrivate::SideWidgetParameters *self,
    int value) {
  self->margin = value;
}

#endif  // QT_CONFIG(lineedit)
#endif  // QT_CONFIG(lineedit)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(lineedit)
#if QT_CONFIG(lineedit)

//  the QMetaType of QLineEditPrivate::SideWidgetParameters, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QLineEditPrivate_SideWidgetParameters() {
  return new QMetaType(QMetaType::fromType<QLineEditPrivate::SideWidgetParameters>());
}

#endif  // QT_CONFIG(lineedit)
#endif  // QT_CONFIG(lineedit)
