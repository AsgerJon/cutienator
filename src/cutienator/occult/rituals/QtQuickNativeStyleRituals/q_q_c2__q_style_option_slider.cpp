//  Edited by hand on 2026-11-25: the compiler found no file
//  'QtQuickNativeStyle/QtQuickNativeStyle' in Qt's Linux kit, as Qt
//  builds QtQuickNativeStyle for macOS and Windows only, so the file
//  stands under that condition and includes the header directly.
//  The class is not exported by Qt and has no virtual function: its
//  constructors and copy constructor call functions Qt's library
//  does not offer, so no ritual is written. Kept as it is when the
//  generator runs again.
#include <QtCore/qglobal.h>
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#if defined(Q_OS_MACOS) || defined(Q_OS_WIN)
#include <QtQuickNativeStyle/6.12.0/QtQuickNativeStyle/private/qqc2qstyleoption_p.h>

#endif  // defined(Q_OS_MACOS) || defined(Q_OS_WIN)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtQuickNativeStyle/QtQuickNativeStyle>

//  QStyleOptionSlider &QQC2::QStyleOptionSlider::operator=(const
//      QStyleOptionSlider &a0)
extern "C" Q_DECL_EXPORT
QQC2::QStyleOptionSlider *ritual_ZN4QQC218QStyleOptionSlideraSERKS0_(
    QQC2::QStyleOptionSlider *self,
    const QQC2::QStyleOptionSlider *a0) {
  return &(self->operator=(*a0));
}

//  reads the data member Qt::Orientation
//      QQC2::QStyleOptionSlider::orientation
extern "C" Q_DECL_EXPORT
Qt::Orientation ritual_get_4QQC218QStyleOptionSlider11orientation(
    QQC2::QStyleOptionSlider *self) {
  return self->orientation;
}

//  writes the data member Qt::Orientation
//      QQC2::QStyleOptionSlider::orientation
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC218QStyleOptionSlider11orientation(
    QQC2::QStyleOptionSlider *self,
    Qt::Orientation value) {
  self->orientation = value;
}

//  reads the data member int QQC2::QStyleOptionSlider::minimum
extern "C" Q_DECL_EXPORT
int ritual_get_4QQC218QStyleOptionSlider7minimum(
    QQC2::QStyleOptionSlider *self) {
  return self->minimum;
}

//  writes the data member int QQC2::QStyleOptionSlider::minimum
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC218QStyleOptionSlider7minimum(
    QQC2::QStyleOptionSlider *self,
    int value) {
  self->minimum = value;
}

//  reads the data member int QQC2::QStyleOptionSlider::maximum
extern "C" Q_DECL_EXPORT
int ritual_get_4QQC218QStyleOptionSlider7maximum(
    QQC2::QStyleOptionSlider *self) {
  return self->maximum;
}

//  writes the data member int QQC2::QStyleOptionSlider::maximum
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC218QStyleOptionSlider7maximum(
    QQC2::QStyleOptionSlider *self,
    int value) {
  self->maximum = value;
}

//  reads the data member TickPosition QQC2::QStyleOptionSlider::tickPosition
extern "C" Q_DECL_EXPORT
QQC2::QStyleOptionSlider::TickPosition ritual_get_4QQC218QStyleOptionSlider12tickPosition(
    QQC2::QStyleOptionSlider *self) {
  return self->tickPosition;
}

//  writes the data member TickPosition
//      QQC2::QStyleOptionSlider::tickPosition
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC218QStyleOptionSlider12tickPosition(
    QQC2::QStyleOptionSlider *self,
    QQC2::QStyleOptionSlider::TickPosition value) {
  self->tickPosition = value;
}

//  reads the data member int QQC2::QStyleOptionSlider::tickInterval
extern "C" Q_DECL_EXPORT
int ritual_get_4QQC218QStyleOptionSlider12tickInterval(
    QQC2::QStyleOptionSlider *self) {
  return self->tickInterval;
}

//  writes the data member int QQC2::QStyleOptionSlider::tickInterval
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC218QStyleOptionSlider12tickInterval(
    QQC2::QStyleOptionSlider *self,
    int value) {
  self->tickInterval = value;
}

//  reads the data member bool QQC2::QStyleOptionSlider::upsideDown
extern "C" Q_DECL_EXPORT
bool ritual_get_4QQC218QStyleOptionSlider10upsideDown(
    QQC2::QStyleOptionSlider *self) {
  return self->upsideDown;
}

//  writes the data member bool QQC2::QStyleOptionSlider::upsideDown
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC218QStyleOptionSlider10upsideDown(
    QQC2::QStyleOptionSlider *self,
    bool value) {
  self->upsideDown = value;
}

//  reads the data member int QQC2::QStyleOptionSlider::sliderPosition
extern "C" Q_DECL_EXPORT
int ritual_get_4QQC218QStyleOptionSlider14sliderPosition(
    QQC2::QStyleOptionSlider *self) {
  return self->sliderPosition;
}

//  writes the data member int QQC2::QStyleOptionSlider::sliderPosition
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC218QStyleOptionSlider14sliderPosition(
    QQC2::QStyleOptionSlider *self,
    int value) {
  self->sliderPosition = value;
}

//  reads the data member int QQC2::QStyleOptionSlider::sliderValue
extern "C" Q_DECL_EXPORT
int ritual_get_4QQC218QStyleOptionSlider11sliderValue(
    QQC2::QStyleOptionSlider *self) {
  return self->sliderValue;
}

//  writes the data member int QQC2::QStyleOptionSlider::sliderValue
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC218QStyleOptionSlider11sliderValue(
    QQC2::QStyleOptionSlider *self,
    int value) {
  self->sliderValue = value;
}

//  reads the data member int QQC2::QStyleOptionSlider::singleStep
extern "C" Q_DECL_EXPORT
int ritual_get_4QQC218QStyleOptionSlider10singleStep(
    QQC2::QStyleOptionSlider *self) {
  return self->singleStep;
}

//  writes the data member int QQC2::QStyleOptionSlider::singleStep
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC218QStyleOptionSlider10singleStep(
    QQC2::QStyleOptionSlider *self,
    int value) {
  self->singleStep = value;
}

//  reads the data member int QQC2::QStyleOptionSlider::pageStep
extern "C" Q_DECL_EXPORT
int ritual_get_4QQC218QStyleOptionSlider8pageStep(
    QQC2::QStyleOptionSlider *self) {
  return self->pageStep;
}

//  writes the data member int QQC2::QStyleOptionSlider::pageStep
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC218QStyleOptionSlider8pageStep(
    QQC2::QStyleOptionSlider *self,
    int value) {
  self->pageStep = value;
}

//  reads the data member qreal QQC2::QStyleOptionSlider::notchTarget
extern "C" Q_DECL_EXPORT
qreal ritual_get_4QQC218QStyleOptionSlider11notchTarget(
    QQC2::QStyleOptionSlider *self) {
  return self->notchTarget;
}

//  writes the data member qreal QQC2::QStyleOptionSlider::notchTarget
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC218QStyleOptionSlider11notchTarget(
    QQC2::QStyleOptionSlider *self,
    qreal value) {
  self->notchTarget = value;
}

//  reads the data member bool QQC2::QStyleOptionSlider::dialWrapping
extern "C" Q_DECL_EXPORT
bool ritual_get_4QQC218QStyleOptionSlider12dialWrapping(
    QQC2::QStyleOptionSlider *self) {
  return self->dialWrapping;
}

//  writes the data member bool QQC2::QStyleOptionSlider::dialWrapping
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC218QStyleOptionSlider12dialWrapping(
    QQC2::QStyleOptionSlider *self,
    bool value) {
  self->dialWrapping = value;
}

//  reads the data member qreal QQC2::QStyleOptionSlider::startAngle
extern "C" Q_DECL_EXPORT
qreal ritual_get_4QQC218QStyleOptionSlider10startAngle(
    QQC2::QStyleOptionSlider *self) {
  return self->startAngle;
}

//  writes the data member qreal QQC2::QStyleOptionSlider::startAngle
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC218QStyleOptionSlider10startAngle(
    QQC2::QStyleOptionSlider *self,
    qreal value) {
  self->startAngle = value;
}

//  reads the data member qreal QQC2::QStyleOptionSlider::endAngle
extern "C" Q_DECL_EXPORT
qreal ritual_get_4QQC218QStyleOptionSlider8endAngle(
    QQC2::QStyleOptionSlider *self) {
  return self->endAngle;
}

//  writes the data member qreal QQC2::QStyleOptionSlider::endAngle
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC218QStyleOptionSlider8endAngle(
    QQC2::QStyleOptionSlider *self,
    qreal value) {
  self->endAngle = value;
}
