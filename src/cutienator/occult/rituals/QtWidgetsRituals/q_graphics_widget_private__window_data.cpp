//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/6.12.0/QtWidgets/private/qgraphicswidget_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtWidgets/qtwidgetsglobal.h>
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#if QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#include <QtWidgets/QtWidgets>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/private/qgraphicswidget_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QGraphicsWidgetPrivate::WindowData::WindowData()
extern "C" Q_DECL_EXPORT
QGraphicsWidgetPrivate::WindowData *ritual_ZN22QGraphicsWidgetPrivate10WindowDataC1Ev() {
  return new QGraphicsWidgetPrivate::WindowData();
}

//  QGraphicsWidgetPrivate::WindowData::~WindowData()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QGraphicsWidgetPrivate10WindowDataD1Ev(
    QGraphicsWidgetPrivate::WindowData *self) {
  delete self;
}

#endif  // QT_CONFIG(graphicsview)
#endif  // QT_CONFIG(graphicsview)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
#include <QtCore/qstring.h>
#include <QtCore/qrect.h>

//  QGraphicsWidgetPrivate::WindowData::WindowData(const
//      QGraphicsWidgetPrivate::WindowData &other)
extern "C" Q_DECL_EXPORT
QGraphicsWidgetPrivate::WindowData *ritual_ZN22QGraphicsWidgetPrivate10WindowDataC1ERKS0_(
    const QGraphicsWidgetPrivate::WindowData *other) {
  return new QGraphicsWidgetPrivate::WindowData(*other);
}

//  reads the data member QString
//      QGraphicsWidgetPrivate::WindowData::windowTitle
extern "C" Q_DECL_EXPORT
QString *ritual_get_22QGraphicsWidgetPrivate10WindowData11windowTitle(
    QGraphicsWidgetPrivate::WindowData *self) {
  return new QString(self->windowTitle);
}

//  writes the data member QString
//      QGraphicsWidgetPrivate::WindowData::windowTitle
extern "C" Q_DECL_EXPORT
void ritual_set_22QGraphicsWidgetPrivate10WindowData11windowTitle(
    QGraphicsWidgetPrivate::WindowData *self,
    const QString *value) {
  self->windowTitle = *value;
}

//  reads the data member QStyle::SubControl
//      QGraphicsWidgetPrivate::WindowData::hoveredSubControl
extern "C" Q_DECL_EXPORT
QStyle::SubControl ritual_get_22QGraphicsWidgetPrivate10WindowData17hoveredSubControl(
    QGraphicsWidgetPrivate::WindowData *self) {
  return self->hoveredSubControl;
}

//  writes the data member QStyle::SubControl
//      QGraphicsWidgetPrivate::WindowData::hoveredSubControl
extern "C" Q_DECL_EXPORT
void ritual_set_22QGraphicsWidgetPrivate10WindowData17hoveredSubControl(
    QGraphicsWidgetPrivate::WindowData *self,
    QStyle::SubControl value) {
  self->hoveredSubControl = value;
}

//  reads the data member Qt::WindowFrameSection
//      QGraphicsWidgetPrivate::WindowData::grabbedSection
extern "C" Q_DECL_EXPORT
Qt::WindowFrameSection ritual_get_22QGraphicsWidgetPrivate10WindowData14grabbedSection(
    QGraphicsWidgetPrivate::WindowData *self) {
  return self->grabbedSection;
}

//  writes the data member Qt::WindowFrameSection
//      QGraphicsWidgetPrivate::WindowData::grabbedSection
extern "C" Q_DECL_EXPORT
void ritual_set_22QGraphicsWidgetPrivate10WindowData14grabbedSection(
    QGraphicsWidgetPrivate::WindowData *self,
    Qt::WindowFrameSection value) {
  self->grabbedSection = value;
}

//  reads the data member uint
//      QGraphicsWidgetPrivate::WindowData::buttonMouseOver
extern "C" Q_DECL_EXPORT
uint ritual_get_22QGraphicsWidgetPrivate10WindowData15buttonMouseOver(
    QGraphicsWidgetPrivate::WindowData *self) {
  return self->buttonMouseOver;
}

//  writes the data member uint
//      QGraphicsWidgetPrivate::WindowData::buttonMouseOver
extern "C" Q_DECL_EXPORT
void ritual_set_22QGraphicsWidgetPrivate10WindowData15buttonMouseOver(
    QGraphicsWidgetPrivate::WindowData *self,
    uint value) {
  self->buttonMouseOver = value;
}

//  reads the data member uint
//      QGraphicsWidgetPrivate::WindowData::buttonSunken
extern "C" Q_DECL_EXPORT
uint ritual_get_22QGraphicsWidgetPrivate10WindowData12buttonSunken(
    QGraphicsWidgetPrivate::WindowData *self) {
  return self->buttonSunken;
}

//  writes the data member uint
//      QGraphicsWidgetPrivate::WindowData::buttonSunken
extern "C" Q_DECL_EXPORT
void ritual_set_22QGraphicsWidgetPrivate10WindowData12buttonSunken(
    QGraphicsWidgetPrivate::WindowData *self,
    uint value) {
  self->buttonSunken = value;
}

//  reads the data member QRectF
//      QGraphicsWidgetPrivate::WindowData::startGeometry
extern "C" Q_DECL_EXPORT
QRectF *ritual_get_22QGraphicsWidgetPrivate10WindowData13startGeometry(
    QGraphicsWidgetPrivate::WindowData *self) {
  return &self->startGeometry;
}

//  writes the data member QRectF
//      QGraphicsWidgetPrivate::WindowData::startGeometry
extern "C" Q_DECL_EXPORT
void ritual_set_22QGraphicsWidgetPrivate10WindowData13startGeometry(
    QGraphicsWidgetPrivate::WindowData *self,
    const QRectF *value) {
  self->startGeometry = *value;
}

//  reads the data member QRect
//      QGraphicsWidgetPrivate::WindowData::buttonRect
extern "C" Q_DECL_EXPORT
QRect *ritual_get_22QGraphicsWidgetPrivate10WindowData10buttonRect(
    QGraphicsWidgetPrivate::WindowData *self) {
  return &self->buttonRect;
}

//  writes the data member QRect
//      QGraphicsWidgetPrivate::WindowData::buttonRect
extern "C" Q_DECL_EXPORT
void ritual_set_22QGraphicsWidgetPrivate10WindowData10buttonRect(
    QGraphicsWidgetPrivate::WindowData *self,
    const QRect *value) {
  self->buttonRect = *value;
}

#endif  // QT_CONFIG(graphicsview)
#endif  // QT_CONFIG(graphicsview)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)

//  the QMetaType of QGraphicsWidgetPrivate::WindowData, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QGraphicsWidgetPrivate_WindowData() {
  return new QMetaType(QMetaType::fromType<QGraphicsWidgetPrivate::WindowData>());
}

#endif  // QT_CONFIG(graphicsview)
#endif  // QT_CONFIG(graphicsview)
