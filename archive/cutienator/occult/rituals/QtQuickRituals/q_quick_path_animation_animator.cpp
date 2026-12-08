//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qquickitemanimation_p_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQuick/qtquickglobal.h>
#include <QtQuick/private/qtquickglobal_p.h>
#if QT_CONFIG(quick_path)
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qquickitemanimation_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qdebug.h>
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qquickanimation_p.h>
#include <QtQuick/private/qquickanimation_p_p.h>
#include <QtQuick/private/qquickanimatorjob_p.h>
#include <QtQuick/private/qquickstatechangescript_p.h>
#include <QtQml/private/qqmlcontext_p.h>
#include <QtQml/qqmlpropertyvaluesource.h>
#include <QtQml/qqml.h>
#include <QtQml/qqmlinfo.h>
#include <QtQml/qqmlexpression.h>
#include <QtQml/private/qqmlstringconverters_p.h>
#include <QtQml/private/qqmlglobal_p.h>
#include <QtQml/private/qqmlmetatype_p.h>
#include <QtQml/private/qqmlvaluetype_p.h>
#include <QtQml/private/qqmlproperty_p.h>
#include <QtQml/private/qqmlengine_p.h>
#include <QtCore/qvariant.h>
#include <QtGui/qcolor.h>
#include <QtCore/qfile.h>
#include <QtQml/private/qparallelanimationgroupjob_p.h>
#include <QtQml/private/qsequentialanimationgroupjob_p.h>
#include <QtCore/qset.h>
#include <QtCore/qrect.h>
#include <QtCore/qpoint.h>
#include <QtCore/qsize.h>
#include <QtCore/qmath.h>
#include <QtQuick/private/qquickitemanimation_p.h>
#include <QtQuick/private/qquickitemanimation_p_p.h>
#include <QtQuick/private/qquickstateoperations_p.h>
#include <QtQml/private/qqmlproperty_p.h>
#if QT_CONFIG(quick_path)
#include <QtQuick/private/qquickpath_p.h>
#endif
#include <QtQml/private/qparallelanimationgroupjob_p.h>
#include <QtQml/private/qsequentialanimationgroupjob_p.h>
#include <QtCore/qmath.h>
#include <QtGui/qtransform.h>
#include <QtQml/qqmlinfo.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtdeclarative/src/quick/util/qquickanimation.cpp, line 2062, as _ZN23QQuickBulkValueAnimator17updateCurrentTimeEi
inline void QQuickBulkValueAnimator::updateCurrentTime(int currentTime)
{
    if (isStopped())
        return;

    const qreal progress = easing.valueForProgress(((m_duration == 0) ? qreal(1) : qreal(currentTime) / qreal(m_duration)));

    if (animValue)
        animValue->setValue(progress);
}

//  from ../qtdeclarative/src/quick/util/qquickanimation.cpp, line 2073, as _ZN23QQuickBulkValueAnimator28topLevelAnimationLoopChangedEv
inline void QQuickBulkValueAnimator::topLevelAnimationLoopChanged()
{
    // Check for new "from" value only when animation has one loop.
    // Otherwise use the initial "from" value for every iteration.
    if (m_loopCount == 1 && fromIsSourced)
        *fromIsSourced = false;
    QAbstractAnimationJob::topLevelAnimationLoopChanged();
}

//  from ../qtdeclarative/src/quick/util/qquickanimation.cpp, line 2045, as _ZN23QQuickBulkValueAnimatorC2Ev
inline QQuickBulkValueAnimator::QQuickBulkValueAnimator()
    : QAbstractAnimationJob(), animValue(nullptr), fromIsSourced(nullptr), m_duration(250)
{
}

//  from ../qtdeclarative/src/quick/util/qquickanimation.cpp, line 2050, as _ZN23QQuickBulkValueAnimatorD2Ev
inline QQuickBulkValueAnimator::~QQuickBulkValueAnimator()
{
    delete animValue;
}

//  from ../qtdeclarative/src/quick/util/qquickanimation.cpp, line 2082, as _ZNK23QQuickBulkValueAnimator14debugAnimationE6QDebug
inline void QQuickBulkValueAnimator::debugAnimation(QDebug d) const
{
    d << "BulkValueAnimation(" << Qt::hex << (const void *) this << Qt::dec << ")" << "duration:" << duration();

    if (animValue) {
        int indentLevel = 1;
        const QAbstractAnimationJob *job = this;
        while ((job = job->group()))
            ++indentLevel;
        animValue->debugUpdater(d, indentLevel);
    }
}

//  from ../qtdeclarative/src/quick/items/qquickitemanimation.cpp, line 989, as _ZN27QQuickPathAnimationAnimatorC1EP26QQuickPathAnimationPrivate
#if QT_CONFIG(quick_path)
inline QQuickPathAnimationAnimator::QQuickPathAnimationAnimator(QQuickPathAnimationPrivate *priv)
    : animationTemplate(priv)
{
}
#endif  // QT_CONFIG(quick_path)

//  from ../qtdeclarative/src/quick/items/qquickitemanimation.cpp, line 994, as _ZN27QQuickPathAnimationAnimatorD1Ev
#if QT_CONFIG(quick_path)
inline QQuickPathAnimationAnimator::~QQuickPathAnimationAnimator()
{
    if (animationTemplate && pathUpdater()) {
        auto it = animationTemplate->activeAnimations.constFind(pathUpdater()->target);
        if (it != animationTemplate->activeAnimations.cend() && it.value() == this)
            animationTemplate->activeAnimations.erase(it);
    }
}
#endif  // QT_CONFIG(quick_path)
//  -----------------------------------------------------------------------

//  A QQuickPathAnimationAnimator that Python can take functions over in. Every QQuickPathAnimationAnimator
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(qml_animation)
typedef int (*CuteQQuickPathAnimationAnimatorCall0)(const void *, int *);
#endif  // QT_CONFIG(qml_animation)
#if QT_CONFIG(qml_animation)
typedef void (*CuteQQuickPathAnimationAnimatorCall1)(const void *, int, int *);
#endif  // QT_CONFIG(qml_animation)
#if QT_CONFIG(qml_animation)
typedef void (*CuteQQuickPathAnimationAnimatorCall2)(const void *, int *);
#endif  // QT_CONFIG(qml_animation)
#if QT_CONFIG(qml_animation)
typedef void (*CuteQQuickPathAnimationAnimatorCall3)(const void *, const QDebug *, int *);
#endif  // QT_CONFIG(qml_animation)
#if QT_CONFIG(qml_animation)
typedef void (*CuteQQuickPathAnimationAnimatorCall4)(const void *, int, int *);
#endif  // QT_CONFIG(qml_animation)
#if QT_CONFIG(qml_animation)
typedef void (*CuteQQuickPathAnimationAnimatorCall5)(const void *, int, int, int *);
#endif  // QT_CONFIG(qml_animation)
#if QT_CONFIG(qml_animation)
typedef void (*CuteQQuickPathAnimationAnimatorCall6)(const void *, int, int *);
#endif  // QT_CONFIG(qml_animation)
class CuteQQuickPathAnimationAnimator : public QQuickPathAnimationAnimator {
public:
  using QQuickPathAnimationAnimator::QQuickPathAnimationAnimator;
  void *taken[7] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(qml_animation)
    if (!std::strcmp(key, "_ZNK21QAbstractAnimationJob8durationEv")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(qml_animation)
#if QT_CONFIG(qml_animation)
    if (!std::strcmp(key, "_ZN21QAbstractAnimationJob17updateCurrentTimeEi")) {
      taken[1] = call;
      return true;
    }
#endif  // QT_CONFIG(qml_animation)
#if QT_CONFIG(qml_animation)
    if (!std::strcmp(key, "_ZN21QAbstractAnimationJob28topLevelAnimationLoopChangedEv")) {
      taken[2] = call;
      return true;
    }
#endif  // QT_CONFIG(qml_animation)
#if QT_CONFIG(qml_animation)
    if (!std::strcmp(key, "_ZNK21QAbstractAnimationJob14debugAnimationE6QDebug")) {
      taken[3] = call;
      return true;
    }
#endif  // QT_CONFIG(qml_animation)
#if QT_CONFIG(qml_animation)
    if (!std::strcmp(key, "_ZN21QAbstractAnimationJob15updateLoopCountEi")) {
      taken[4] = call;
      return true;
    }
#endif  // QT_CONFIG(qml_animation)
#if QT_CONFIG(qml_animation)
    if (!std::strcmp(key, "_ZN21QAbstractAnimationJob11updateStateENS_5StateES0_")) {
      taken[5] = call;
      return true;
    }
#endif  // QT_CONFIG(qml_animation)
#if QT_CONFIG(qml_animation)
    if (!std::strcmp(key, "_ZN21QAbstractAnimationJob15updateDirectionENS_9DirectionE")) {
      taken[6] = call;
      return true;
    }
#endif  // QT_CONFIG(qml_animation)
    return false;
  }

#if QT_CONFIG(qml_animation)
  //  int QQuickBulkValueAnimator::duration() const
  int duration() const override {
    if (taken[0]) {
      int handled = 0;
      CuteQQuickPathAnimationAnimatorCall0 call = reinterpret_cast<CuteQQuickPathAnimationAnimatorCall0>(taken[0]);
      int given = call(this, &handled);
      if (handled) return given;
    }
    return QQuickBulkValueAnimator::duration();
  }
#endif  // QT_CONFIG(qml_animation)

#if QT_CONFIG(qml_animation)
  //  void QQuickBulkValueAnimator::updateCurrentTime(int currentTime)
  void updateCurrentTime(int currentTime) override {
    if (taken[1]) {
      int handled = 0;
      CuteQQuickPathAnimationAnimatorCall1 call = reinterpret_cast<CuteQQuickPathAnimationAnimatorCall1>(taken[1]);
      call(this, currentTime, &handled);
      if (handled) return;
    }
    QQuickBulkValueAnimator::updateCurrentTime(currentTime);
  }
#endif  // QT_CONFIG(qml_animation)

#if QT_CONFIG(qml_animation)
  //  void QQuickBulkValueAnimator::topLevelAnimationLoopChanged()
  void topLevelAnimationLoopChanged() override {
    if (taken[2]) {
      int handled = 0;
      CuteQQuickPathAnimationAnimatorCall2 call = reinterpret_cast<CuteQQuickPathAnimationAnimatorCall2>(taken[2]);
      call(this, &handled);
      if (handled) return;
    }
    QQuickBulkValueAnimator::topLevelAnimationLoopChanged();
  }
#endif  // QT_CONFIG(qml_animation)

#if QT_CONFIG(qml_animation)
  //  void QQuickBulkValueAnimator::debugAnimation(QDebug d) const
  void debugAnimation(QDebug d) const override {
    if (taken[3]) {
      int handled = 0;
      CuteQQuickPathAnimationAnimatorCall3 call = reinterpret_cast<CuteQQuickPathAnimationAnimatorCall3>(taken[3]);
      call(this, &d, &handled);
      if (handled) return;
    }
    QQuickBulkValueAnimator::debugAnimation(d);
  }
#endif  // QT_CONFIG(qml_animation)

#if QT_CONFIG(qml_animation)
  //  void QAbstractAnimationJob::updateLoopCount(int a0)
  void updateLoopCount(int a0) override {
    if (taken[4]) {
      int handled = 0;
      CuteQQuickPathAnimationAnimatorCall4 call = reinterpret_cast<CuteQQuickPathAnimationAnimatorCall4>(taken[4]);
      call(this, a0, &handled);
      if (handled) return;
    }
    QAbstractAnimationJob::updateLoopCount(a0);
  }
#endif  // QT_CONFIG(qml_animation)

#if QT_CONFIG(qml_animation)
  //  void QAbstractAnimationJob::updateState(QAbstractAnimationJob::State
  //      newState, QAbstractAnimationJob::State oldState)
  void updateState(
      QAbstractAnimationJob::State newState,
      QAbstractAnimationJob::State oldState) override {
    if (taken[5]) {
      int handled = 0;
      CuteQQuickPathAnimationAnimatorCall5 call = reinterpret_cast<CuteQQuickPathAnimationAnimatorCall5>(taken[5]);
      call(this, static_cast<int>(newState), static_cast<int>(oldState), &handled);
      if (handled) return;
    }
    QAbstractAnimationJob::updateState(newState, oldState);
  }
#endif  // QT_CONFIG(qml_animation)

#if QT_CONFIG(qml_animation)
  //  void QAbstractAnimationJob::updateDirection(QAbstractAnimationJob::Di
  //      rection direction)
  void updateDirection(QAbstractAnimationJob::Direction direction) override {
    if (taken[6]) {
      int handled = 0;
      CuteQQuickPathAnimationAnimatorCall6 call = reinterpret_cast<CuteQQuickPathAnimationAnimatorCall6>(taken[6]);
      call(this, static_cast<int>(direction), &handled);
      if (handled) return;
    }
    QAbstractAnimationJob::updateDirection(direction);
  }
#endif  // QT_CONFIG(qml_animation)
};

//  QQuickPathAnimationAnimator::QQuickPathAnimationAnimator(QQuickPathAnimat
//      ionPrivate *a0)
extern "C" Q_DECL_EXPORT
QQuickPathAnimationAnimator *ritual_ZN27QQuickPathAnimationAnimatorC1EP26QQuickPathAnimationPrivate(
    QQuickPathAnimationPrivate *a0) {
  return new CuteQQuickPathAnimationAnimator(a0);
}

//  QQuickPathAnimationAnimator::~QQuickPathAnimationAnimator()
extern "C" Q_DECL_EXPORT
void ritual_ZN27QQuickPathAnimationAnimatorD1Ev(
    QQuickPathAnimationAnimator *self) {
  delete self;
}

//  void QQuickPathAnimationAnimator::clearTemplate()
extern "C" Q_DECL_EXPORT
void ritual_ZN27QQuickPathAnimationAnimator13clearTemplateEv(
    QQuickPathAnimationAnimator *self) {
  self->clearTemplate();
}

//  QQuickPathAnimationUpdater *QQuickPathAnimationAnimator::pathUpdater()
//      const
extern "C" Q_DECL_EXPORT
QQuickPathAnimationUpdater *ritual_ZNK27QQuickPathAnimationAnimator11pathUpdaterEv(
    const QQuickPathAnimationAnimator *self) {
  return self->pathUpdater();
}

//  a Python function taken by a CuteQQuickPathAnimationAnimator, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQuickPathAnimationAnimator(
    QQuickPathAnimationAnimator *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQuickPathAnimationAnimator *>(self)->take(key, call);
}

#endif  // QT_CONFIG(quick_path)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(quick_path)

//  reads the data member QQuickPathAnimationPrivate *
//      QQuickPathAnimationAnimator::animationTemplate
extern "C" Q_DECL_EXPORT
QQuickPathAnimationPrivate *ritual_get_27QQuickPathAnimationAnimator17animationTemplate(
    QQuickPathAnimationAnimator *self) {
  return self->animationTemplate;
}

//  writes the data member QQuickPathAnimationPrivate *
//      QQuickPathAnimationAnimator::animationTemplate
extern "C" Q_DECL_EXPORT
void ritual_set_27QQuickPathAnimationAnimator17animationTemplate(
    QQuickPathAnimationAnimator *self,
    QQuickPathAnimationPrivate *value) {
  self->animationTemplate = value;
}

#endif  // QT_CONFIG(quick_path)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>

#if QT_CONFIG(quick_path)

//  QHash<QQuickItem *, QQuickPathAnimationAnimator *>: QHash<QQuickItem *,
//      QQuickPathAnimationAnimator *>()
extern "C" Q_DECL_EXPORT
QHash<QQuickItem *, QQuickPathAnimationAnimator *> *ritual_map_make_QHash_QQuickItem_ptr_QQuickPathAnimationAnimator_ptr() {
  return new QHash<QQuickItem *, QQuickPathAnimationAnimator *>();
}

//  QHash<QQuickItem *, QQuickPathAnimationAnimator *>: insert(const Key
//      &key, const T &value)
extern "C" Q_DECL_EXPORT
void ritual_map_put_QHash_QQuickItem_ptr_QQuickPathAnimationAnimator_ptr(
    QHash<QQuickItem *, QQuickPathAnimationAnimator *> *self,
    QQuickItem *key,
    QQuickPathAnimationAnimator *value) {
  self->insert(key, value);
}

//  QHash<QQuickItem *, QQuickPathAnimationAnimator *>: size() const
extern "C" Q_DECL_EXPORT
long long ritual_map_size_QHash_QQuickItem_ptr_QQuickPathAnimationAnimator_ptr(
    const QHash<QQuickItem *, QQuickPathAnimationAnimator *> *self) {
  return self->size();
}

//  QHash<QQuickItem *, QQuickPathAnimationAnimator *>: the key at a place
extern "C" Q_DECL_EXPORT
QQuickItem *ritual_map_key_QHash_QQuickItem_ptr_QQuickPathAnimationAnimator_ptr(
    const QHash<QQuickItem *, QQuickPathAnimationAnimator *> *self,
    long long index) {
  return *std::next(self->keyBegin(), index);
}

//  QHash<QQuickItem *, QQuickPathAnimationAnimator *>: the value at a place
extern "C" Q_DECL_EXPORT
QQuickPathAnimationAnimator *ritual_map_value_QHash_QQuickItem_ptr_QQuickPathAnimationAnimator_ptr(
    const QHash<QQuickItem *, QQuickPathAnimationAnimator *> *self,
    long long index) {
  return *std::next(self->constBegin(), index);
}

//  QHash<QQuickItem *, QQuickPathAnimationAnimator *>: contains(const Key
//      &key) const
extern "C" Q_DECL_EXPORT
bool ritual_map_has_QHash_QQuickItem_ptr_QQuickPathAnimationAnimator_ptr(
    const QHash<QQuickItem *, QQuickPathAnimationAnimator *> *self,
    QQuickItem *key) {
  return self->contains(key);
}

//  QHash<QQuickItem *, QQuickPathAnimationAnimator *>: value(const Key &key)
//      const
extern "C" Q_DECL_EXPORT
QQuickPathAnimationAnimator *ritual_map_get_QHash_QQuickItem_ptr_QQuickPathAnimationAnimator_ptr(
    const QHash<QQuickItem *, QQuickPathAnimationAnimator *> *self,
    QQuickItem *key) {
  return self->value(key);
}

//  QHash<QQuickItem *, QQuickPathAnimationAnimator *>: ~QHash()
extern "C" Q_DECL_EXPORT
void ritual_map_drop_QHash_QQuickItem_ptr_QQuickPathAnimationAnimator_ptr(
    QHash<QQuickItem *, QQuickPathAnimationAnimator *> *self) {
  delete self;
}

#endif  // QT_CONFIG(quick_path)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(quick_path)

//  the QMetaType of QQuickPathAnimationAnimator, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickPathAnimationAnimator() {
  return new QMetaType(QMetaType::fromType<QQuickPathAnimationAnimator>());
}

//  the QMetaType of QHash<QQuickItem *, QQuickPathAnimationAnimator *>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_map_meta_type_QHash_QQuickItem_ptr_QQuickPathAnimationAnimator_ptr() {
  return new QMetaType(QMetaType::fromType<QHash<QQuickItem *, QQuickPathAnimationAnimator *>>());
}

//  the QMetaAssociation of QHash<QQuickItem *, QQuickPathAnimationAnimator
//      *>, as QMetaAssociation::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaAssociation *ritual_map_meta_association_QHash_QQuickItem_ptr_QQuickPathAnimationAnimator_ptr() {
  return new QMetaAssociation(QMetaAssociation::fromContainer<QHash<QQuickItem *, QQuickPathAnimationAnimator *>>());
}

#endif  // QT_CONFIG(quick_path)
