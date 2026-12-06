//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/6.12.0/QtWidgets/private/qwidget_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtWidgets/6.12.0/QtWidgets/private/qtwidgetsglobal_p.h>
#include <QtWidgets/QtWidgets>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/6.12.0/QtWidgets/private/qwidget_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>
#include <QtCore/qrect.h>

//  reads the data member QBackingStore * QTLWExtra::backingStore
extern "C" Q_DECL_EXPORT
QBackingStore *ritual_get_9QTLWExtra12backingStore(QTLWExtra *self) {
  return self->backingStore;
}

//  writes the data member QBackingStore * QTLWExtra::backingStore
extern "C" Q_DECL_EXPORT
void ritual_set_9QTLWExtra12backingStore(
    QTLWExtra *self,
    QBackingStore *value) {
  self->backingStore = value;
}

//  reads the data member QPainter * QTLWExtra::sharedPainter
extern "C" Q_DECL_EXPORT
QPainter *ritual_get_9QTLWExtra13sharedPainter(QTLWExtra *self) {
  return self->sharedPainter;
}

//  writes the data member QPainter * QTLWExtra::sharedPainter
extern "C" Q_DECL_EXPORT
void ritual_set_9QTLWExtra13sharedPainter(QTLWExtra *self, QPainter *value) {
  self->sharedPainter = value;
}

//  reads the data member QWidgetWindow * QTLWExtra::window
extern "C" Q_DECL_EXPORT
QWidgetWindow *ritual_get_9QTLWExtra6window(QTLWExtra *self) {
  return self->window;
}

//  writes the data member QWidgetWindow * QTLWExtra::window
extern "C" Q_DECL_EXPORT
void ritual_set_9QTLWExtra6window(QTLWExtra *self, QWidgetWindow *value) {
  self->window = value;
}

//  reads the data member QString QTLWExtra::caption
extern "C" Q_DECL_EXPORT
QString *ritual_get_9QTLWExtra7caption(QTLWExtra *self) {
  return new QString(self->caption);
}

//  writes the data member QString QTLWExtra::caption
extern "C" Q_DECL_EXPORT
void ritual_set_9QTLWExtra7caption(QTLWExtra *self, const QString *value) {
  self->caption = *value;
}

//  reads the data member QString QTLWExtra::iconText
extern "C" Q_DECL_EXPORT
QString *ritual_get_9QTLWExtra8iconText(QTLWExtra *self) {
  return new QString(self->iconText);
}

//  writes the data member QString QTLWExtra::iconText
extern "C" Q_DECL_EXPORT
void ritual_set_9QTLWExtra8iconText(QTLWExtra *self, const QString *value) {
  self->iconText = *value;
}

//  reads the data member QString QTLWExtra::role
extern "C" Q_DECL_EXPORT
QString *ritual_get_9QTLWExtra4role(QTLWExtra *self) {
  return new QString(self->role);
}

//  writes the data member QString QTLWExtra::role
extern "C" Q_DECL_EXPORT
void ritual_set_9QTLWExtra4role(QTLWExtra *self, const QString *value) {
  self->role = *value;
}

//  reads the data member QString QTLWExtra::filePath
extern "C" Q_DECL_EXPORT
QString *ritual_get_9QTLWExtra8filePath(QTLWExtra *self) {
  return new QString(self->filePath);
}

//  writes the data member QString QTLWExtra::filePath
extern "C" Q_DECL_EXPORT
void ritual_set_9QTLWExtra8filePath(QTLWExtra *self, const QString *value) {
  self->filePath = *value;
}

//  reads the data member short QTLWExtra::incw
extern "C" Q_DECL_EXPORT
short ritual_get_9QTLWExtra4incw(QTLWExtra *self) {
  return self->incw;
}

//  writes the data member short QTLWExtra::incw
extern "C" Q_DECL_EXPORT
void ritual_set_9QTLWExtra4incw(QTLWExtra *self, short value) {
  self->incw = value;
}

//  reads the data member short QTLWExtra::inch
extern "C" Q_DECL_EXPORT
short ritual_get_9QTLWExtra4inch(QTLWExtra *self) {
  return self->inch;
}

//  writes the data member short QTLWExtra::inch
extern "C" Q_DECL_EXPORT
void ritual_set_9QTLWExtra4inch(QTLWExtra *self, short value) {
  self->inch = value;
}

//  reads the data member short QTLWExtra::basew
extern "C" Q_DECL_EXPORT
short ritual_get_9QTLWExtra5basew(QTLWExtra *self) {
  return self->basew;
}

//  writes the data member short QTLWExtra::basew
extern "C" Q_DECL_EXPORT
void ritual_set_9QTLWExtra5basew(QTLWExtra *self, short value) {
  self->basew = value;
}

//  reads the data member short QTLWExtra::baseh
extern "C" Q_DECL_EXPORT
short ritual_get_9QTLWExtra5baseh(QTLWExtra *self) {
  return self->baseh;
}

//  writes the data member short QTLWExtra::baseh
extern "C" Q_DECL_EXPORT
void ritual_set_9QTLWExtra5baseh(QTLWExtra *self, short value) {
  self->baseh = value;
}

//  reads the data member QRect QTLWExtra::frameStrut
extern "C" Q_DECL_EXPORT
QRect *ritual_get_9QTLWExtra10frameStrut(QTLWExtra *self) {
  return &self->frameStrut;
}

//  writes the data member QRect QTLWExtra::frameStrut
extern "C" Q_DECL_EXPORT
void ritual_set_9QTLWExtra10frameStrut(QTLWExtra *self, const QRect *value) {
  self->frameStrut = *value;
}

//  reads the data member QRect QTLWExtra::normalGeometry
extern "C" Q_DECL_EXPORT
QRect *ritual_get_9QTLWExtra14normalGeometry(QTLWExtra *self) {
  return &self->normalGeometry;
}

//  writes the data member QRect QTLWExtra::normalGeometry
extern "C" Q_DECL_EXPORT
void ritual_set_9QTLWExtra14normalGeometry(
    QTLWExtra *self,
    const QRect *value) {
  self->normalGeometry = *value;
}

//  reads the data member Qt::WindowFlags QTLWExtra::savedFlags
extern "C" Q_DECL_EXPORT
int ritual_get_9QTLWExtra10savedFlags(QTLWExtra *self) {
  return static_cast<int>(self->savedFlags.toInt());
}

//  writes the data member Qt::WindowFlags QTLWExtra::savedFlags
extern "C" Q_DECL_EXPORT
void ritual_set_9QTLWExtra10savedFlags(QTLWExtra *self, int value) {
  self->savedFlags = QFlags<Qt::WindowType>::fromInt(value);
}

//  reads the data member uint QTLWExtra::opacity
extern "C" Q_DECL_EXPORT
uint ritual_get_9QTLWExtra7opacity(QTLWExtra *self) {
  return self->opacity;
}

//  writes the data member uint QTLWExtra::opacity
extern "C" Q_DECL_EXPORT
void ritual_set_9QTLWExtra7opacity(QTLWExtra *self, uint value) {
  self->opacity = value;
}

//  reads the data member uint QTLWExtra::posIncludesFrame
extern "C" Q_DECL_EXPORT
uint ritual_get_9QTLWExtra16posIncludesFrame(QTLWExtra *self) {
  return self->posIncludesFrame;
}

//  writes the data member uint QTLWExtra::posIncludesFrame
extern "C" Q_DECL_EXPORT
void ritual_set_9QTLWExtra16posIncludesFrame(QTLWExtra *self, uint value) {
  self->posIncludesFrame = value;
}

//  reads the data member uint QTLWExtra::sizeAdjusted
extern "C" Q_DECL_EXPORT
uint ritual_get_9QTLWExtra12sizeAdjusted(QTLWExtra *self) {
  return self->sizeAdjusted;
}

//  writes the data member uint QTLWExtra::sizeAdjusted
extern "C" Q_DECL_EXPORT
void ritual_set_9QTLWExtra12sizeAdjusted(QTLWExtra *self, uint value) {
  self->sizeAdjusted = value;
}

//  reads the data member uint QTLWExtra::embedded
extern "C" Q_DECL_EXPORT
uint ritual_get_9QTLWExtra8embedded(QTLWExtra *self) {
  return self->embedded;
}

//  writes the data member uint QTLWExtra::embedded
extern "C" Q_DECL_EXPORT
void ritual_set_9QTLWExtra8embedded(QTLWExtra *self, uint value) {
  self->embedded = value;
}

//  reads the data member uint
//      QTLWExtra::explicitContentsMarginsRespectsSafeArea
extern "C" Q_DECL_EXPORT
uint ritual_get_9QTLWExtra39explicitContentsMarginsRespectsSafeArea(
    QTLWExtra *self) {
  return self->explicitContentsMarginsRespectsSafeArea;
}

//  writes the data member uint
//      QTLWExtra::explicitContentsMarginsRespectsSafeArea
extern "C" Q_DECL_EXPORT
void ritual_set_9QTLWExtra39explicitContentsMarginsRespectsSafeArea(
    QTLWExtra *self,
    uint value) {
  self->explicitContentsMarginsRespectsSafeArea = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtGui/qscreen.h>

//  reads the data member QPointer<QScreen> QTLWExtra::initialScreen
extern "C" Q_DECL_EXPORT
QScreen *ritual_get_9QTLWExtra13initialScreen(QTLWExtra *self) {
  return (self->initialScreen).data();
}

//  writes the data member QPointer<QScreen> QTLWExtra::initialScreen
extern "C" Q_DECL_EXPORT
void ritual_set_9QTLWExtra13initialScreen(QTLWExtra *self, QScreen *value) {
  self->initialScreen = QPointer<QScreen>(value);
}
