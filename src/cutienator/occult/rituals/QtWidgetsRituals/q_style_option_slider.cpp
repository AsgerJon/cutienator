//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/qstyleoption.h, Qt 6.12.0. Changes made here are lost.
#include <QtWidgets/qtwidgetsglobal.h>
#if QT_CONFIG(slider)
#include <QtWidgets/qstyleoption.h>

//  QStyleOptionSlider::QStyleOptionSlider()
extern "C" Q_DECL_EXPORT
QStyleOptionSlider *ritual_ZN18QStyleOptionSliderC1Ev() {
  return new QStyleOptionSlider();
}

//  QStyleOptionSlider::QStyleOptionSlider(const QStyleOptionSlider &other)
extern "C" Q_DECL_EXPORT
QStyleOptionSlider *ritual_ZN18QStyleOptionSliderC1ERKS_(
    const QStyleOptionSlider *other) {
  return new QStyleOptionSlider(*other);
}

//  QStyleOptionSlider &QStyleOptionSlider::operator=(const
//      QStyleOptionSlider &a0)
extern "C" Q_DECL_EXPORT
QStyleOptionSlider *ritual_ZN18QStyleOptionSlideraSERKS_(
    QStyleOptionSlider *self,
    const QStyleOptionSlider *a0) {
  return &(self->operator=(*a0));
}

//  QStyleOptionSlider::QStyleOptionSlider(int version)
extern "C" Q_DECL_EXPORT
QStyleOptionSlider *ritual_ZN18QStyleOptionSliderC1Ei(int version) {
  return new QStyleOptionSlider(version);
}

//  QStyleOptionSlider::~QStyleOptionSlider()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QStyleOptionSliderD1Ev(QStyleOptionSlider *self) {
  delete self;
}

#endif  // QT_CONFIG(slider)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(slider)

//  reads the data member Qt::Orientation QStyleOptionSlider::orientation
extern "C" Q_DECL_EXPORT
Qt::Orientation ritual_get_18QStyleOptionSlider11orientation(
    QStyleOptionSlider *self) {
  return self->orientation;
}

//  writes the data member Qt::Orientation QStyleOptionSlider::orientation
extern "C" Q_DECL_EXPORT
void ritual_set_18QStyleOptionSlider11orientation(
    QStyleOptionSlider *self,
    Qt::Orientation value) {
  self->orientation = value;
}

//  reads the data member int QStyleOptionSlider::minimum
extern "C" Q_DECL_EXPORT
int ritual_get_18QStyleOptionSlider7minimum(QStyleOptionSlider *self) {
  return self->minimum;
}

//  writes the data member int QStyleOptionSlider::minimum
extern "C" Q_DECL_EXPORT
void ritual_set_18QStyleOptionSlider7minimum(
    QStyleOptionSlider *self,
    int value) {
  self->minimum = value;
}

//  reads the data member int QStyleOptionSlider::maximum
extern "C" Q_DECL_EXPORT
int ritual_get_18QStyleOptionSlider7maximum(QStyleOptionSlider *self) {
  return self->maximum;
}

//  writes the data member int QStyleOptionSlider::maximum
extern "C" Q_DECL_EXPORT
void ritual_set_18QStyleOptionSlider7maximum(
    QStyleOptionSlider *self,
    int value) {
  self->maximum = value;
}

//  reads the data member QSlider::TickPosition
//      QStyleOptionSlider::tickPosition
extern "C" Q_DECL_EXPORT
QSlider::TickPosition ritual_get_18QStyleOptionSlider12tickPosition(
    QStyleOptionSlider *self) {
  return self->tickPosition;
}

//  writes the data member QSlider::TickPosition
//      QStyleOptionSlider::tickPosition
extern "C" Q_DECL_EXPORT
void ritual_set_18QStyleOptionSlider12tickPosition(
    QStyleOptionSlider *self,
    QSlider::TickPosition value) {
  self->tickPosition = value;
}

//  reads the data member int QStyleOptionSlider::tickInterval
extern "C" Q_DECL_EXPORT
int ritual_get_18QStyleOptionSlider12tickInterval(QStyleOptionSlider *self) {
  return self->tickInterval;
}

//  writes the data member int QStyleOptionSlider::tickInterval
extern "C" Q_DECL_EXPORT
void ritual_set_18QStyleOptionSlider12tickInterval(
    QStyleOptionSlider *self,
    int value) {
  self->tickInterval = value;
}

//  reads the data member bool QStyleOptionSlider::upsideDown
extern "C" Q_DECL_EXPORT
bool ritual_get_18QStyleOptionSlider10upsideDown(QStyleOptionSlider *self) {
  return self->upsideDown;
}

//  writes the data member bool QStyleOptionSlider::upsideDown
extern "C" Q_DECL_EXPORT
void ritual_set_18QStyleOptionSlider10upsideDown(
    QStyleOptionSlider *self,
    bool value) {
  self->upsideDown = value;
}

//  reads the data member int QStyleOptionSlider::sliderPosition
extern "C" Q_DECL_EXPORT
int ritual_get_18QStyleOptionSlider14sliderPosition(
    QStyleOptionSlider *self) {
  return self->sliderPosition;
}

//  writes the data member int QStyleOptionSlider::sliderPosition
extern "C" Q_DECL_EXPORT
void ritual_set_18QStyleOptionSlider14sliderPosition(
    QStyleOptionSlider *self,
    int value) {
  self->sliderPosition = value;
}

//  reads the data member int QStyleOptionSlider::sliderValue
extern "C" Q_DECL_EXPORT
int ritual_get_18QStyleOptionSlider11sliderValue(QStyleOptionSlider *self) {
  return self->sliderValue;
}

//  writes the data member int QStyleOptionSlider::sliderValue
extern "C" Q_DECL_EXPORT
void ritual_set_18QStyleOptionSlider11sliderValue(
    QStyleOptionSlider *self,
    int value) {
  self->sliderValue = value;
}

//  reads the data member int QStyleOptionSlider::singleStep
extern "C" Q_DECL_EXPORT
int ritual_get_18QStyleOptionSlider10singleStep(QStyleOptionSlider *self) {
  return self->singleStep;
}

//  writes the data member int QStyleOptionSlider::singleStep
extern "C" Q_DECL_EXPORT
void ritual_set_18QStyleOptionSlider10singleStep(
    QStyleOptionSlider *self,
    int value) {
  self->singleStep = value;
}

//  reads the data member int QStyleOptionSlider::pageStep
extern "C" Q_DECL_EXPORT
int ritual_get_18QStyleOptionSlider8pageStep(QStyleOptionSlider *self) {
  return self->pageStep;
}

//  writes the data member int QStyleOptionSlider::pageStep
extern "C" Q_DECL_EXPORT
void ritual_set_18QStyleOptionSlider8pageStep(
    QStyleOptionSlider *self,
    int value) {
  self->pageStep = value;
}

//  reads the data member qreal QStyleOptionSlider::notchTarget
extern "C" Q_DECL_EXPORT
qreal ritual_get_18QStyleOptionSlider11notchTarget(
    QStyleOptionSlider *self) {
  return self->notchTarget;
}

//  writes the data member qreal QStyleOptionSlider::notchTarget
extern "C" Q_DECL_EXPORT
void ritual_set_18QStyleOptionSlider11notchTarget(
    QStyleOptionSlider *self,
    qreal value) {
  self->notchTarget = value;
}

//  reads the data member bool QStyleOptionSlider::dialWrapping
extern "C" Q_DECL_EXPORT
bool ritual_get_18QStyleOptionSlider12dialWrapping(
    QStyleOptionSlider *self) {
  return self->dialWrapping;
}

//  writes the data member bool QStyleOptionSlider::dialWrapping
extern "C" Q_DECL_EXPORT
void ritual_set_18QStyleOptionSlider12dialWrapping(
    QStyleOptionSlider *self,
    bool value) {
  self->dialWrapping = value;
}

//  reads the data member Qt::KeyboardModifiers
//      QStyleOptionSlider::keyboardModifiers
extern "C" Q_DECL_EXPORT
int ritual_get_18QStyleOptionSlider17keyboardModifiers(
    QStyleOptionSlider *self) {
  return static_cast<int>(self->keyboardModifiers.toInt());
}

//  writes the data member Qt::KeyboardModifiers
//      QStyleOptionSlider::keyboardModifiers
extern "C" Q_DECL_EXPORT
void ritual_set_18QStyleOptionSlider17keyboardModifiers(
    QStyleOptionSlider *self,
    int value) {
  self->keyboardModifiers = QFlags<Qt::KeyboardModifier>::fromInt(value);
}

#endif  // QT_CONFIG(slider)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(slider)

//  the QMetaType of QStyleOptionSlider, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QStyleOptionSlider() {
  return new QMetaType(QMetaType::fromType<QStyleOptionSlider>());
}

#endif  // QT_CONFIG(slider)
