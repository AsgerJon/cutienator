//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/6.12.0/QtWidgets/private/qstyleanimation_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/qglobal.h>
#include <QtWidgets/qtwidgetsglobal.h>
#include <QtWidgets/6.12.0/QtWidgets/private/qtwidgetsglobal_p.h>
#if QT_CONFIG(animation)
#if QT_CONFIG(animation)
#include <QtWidgets/6.12.0/QtWidgets/private/qtwidgetsglobal_p.h>
#include <QtWidgets/QtWidgets>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/6.12.0/QtWidgets/private/qstyleanimation_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtGui/qimage.h>

//  Only a class built on QBlendStyleAnimation may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQBlendStyleAnimation : QBlendStyleAnimation {
  using QBlendStyleAnimation::updateCurrentTime;
};

//  const QMetaObject *QBlendStyleAnimation::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK20QBlendStyleAnimation10metaObjectEv(
    const QBlendStyleAnimation *self) {
  return self->metaObject();
}

//  void *QBlendStyleAnimation::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN20QBlendStyleAnimation11qt_metacastEPKc(
    QBlendStyleAnimation *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QBlendStyleAnimation::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN20QBlendStyleAnimation11qt_metacallEN11QMetaObject4CallEiPPv(
    QBlendStyleAnimation *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QBlendStyleAnimation::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN20QBlendStyleAnimation2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QBlendStyleAnimation::tr(s, c, n));
}

//  QBlendStyleAnimation::QBlendStyleAnimation(Type type, QObject *target)
extern "C" Q_DECL_EXPORT
QBlendStyleAnimation *ritual_ZN20QBlendStyleAnimationC1ENS_4TypeEP7QObject(
    QBlendStyleAnimation::Type type,
    QObject *target) {
  return new QBlendStyleAnimation(type, target);
}

//  QImage QBlendStyleAnimation::startImage() const
extern "C" Q_DECL_EXPORT
QImage *ritual_ZNK20QBlendStyleAnimation10startImageEv(
    const QBlendStyleAnimation *self) {
  return new QImage(self->startImage());
}

//  void QBlendStyleAnimation::setStartImage(const QImage &image)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QBlendStyleAnimation13setStartImageERK6QImage(
    QBlendStyleAnimation *self,
    const QImage *image) {
  self->setStartImage(*image);
}

//  QImage QBlendStyleAnimation::endImage() const
extern "C" Q_DECL_EXPORT
QImage *ritual_ZNK20QBlendStyleAnimation8endImageEv(
    const QBlendStyleAnimation *self) {
  return new QImage(self->endImage());
}

//  void QBlendStyleAnimation::setEndImage(const QImage &image)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QBlendStyleAnimation11setEndImageERK6QImage(
    QBlendStyleAnimation *self,
    const QImage *image) {
  self->setEndImage(*image);
}

//  QImage QBlendStyleAnimation::currentImage() const
extern "C" Q_DECL_EXPORT
QImage *ritual_ZNK20QBlendStyleAnimation12currentImageEv(
    const QBlendStyleAnimation *self) {
  return new QImage(self->currentImage());
}

//  void QBlendStyleAnimation::updateCurrentTime(int time)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QBlendStyleAnimation17updateCurrentTimeEi(
    QBlendStyleAnimation *self,
    int time) {
  self->updateCurrentTime(time);
}

//  void QBlendStyleAnimation::updateCurrentTime(int time)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN20QBlendStyleAnimation17updateCurrentTimeEi(
    QBlendStyleAnimation *self,
    int time) {
  static_cast<OwnQBlendStyleAnimation *>(self)->OwnQBlendStyleAnimation::updateCurrentTime(
      time);
}

#endif  // QT_CONFIG(animation)
#endif  // QT_CONFIG(animation)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(animation)
#if QT_CONFIG(animation)

//  reads the data member Type QBlendStyleAnimation::_type
extern "C" Q_DECL_EXPORT
QBlendStyleAnimation::Type ritual_get_20QBlendStyleAnimation5_type(
    QBlendStyleAnimation *self) {
  return self->_type;
}

//  writes the data member Type QBlendStyleAnimation::_type
extern "C" Q_DECL_EXPORT
void ritual_set_20QBlendStyleAnimation5_type(
    QBlendStyleAnimation *self,
    QBlendStyleAnimation::Type value) {
  self->_type = value;
}

//  reads the data member QImage QBlendStyleAnimation::_start
extern "C" Q_DECL_EXPORT
QImage *ritual_get_20QBlendStyleAnimation6_start(
    QBlendStyleAnimation *self) {
  return &self->_start;
}

//  writes the data member QImage QBlendStyleAnimation::_start
extern "C" Q_DECL_EXPORT
void ritual_set_20QBlendStyleAnimation6_start(
    QBlendStyleAnimation *self,
    const QImage *value) {
  self->_start = *value;
}

//  reads the data member QImage QBlendStyleAnimation::_end
extern "C" Q_DECL_EXPORT
QImage *ritual_get_20QBlendStyleAnimation4_end(QBlendStyleAnimation *self) {
  return &self->_end;
}

//  writes the data member QImage QBlendStyleAnimation::_end
extern "C" Q_DECL_EXPORT
void ritual_set_20QBlendStyleAnimation4_end(
    QBlendStyleAnimation *self,
    const QImage *value) {
  self->_end = *value;
}

//  reads the data member QImage QBlendStyleAnimation::_current
extern "C" Q_DECL_EXPORT
QImage *ritual_get_20QBlendStyleAnimation8_current(
    QBlendStyleAnimation *self) {
  return &self->_current;
}

//  writes the data member QImage QBlendStyleAnimation::_current
extern "C" Q_DECL_EXPORT
void ritual_set_20QBlendStyleAnimation8_current(
    QBlendStyleAnimation *self,
    const QImage *value) {
  self->_current = *value;
}

#endif  // QT_CONFIG(animation)
#endif  // QT_CONFIG(animation)
