//  Written by dev_tooling.RitualGenerator from the records of
//  QtConcurrent/qtconcurrentrunbase.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtConcurrent/qtconcurrent_global.h>
#if !defined(QT_NO_CONCURRENT)
#if !defined(Q_QDOC)
#include <QtConcurrent/qtconcurrentrunbase.h>

//  QtConcurrent::TaskStartParameters::~TaskStartParameters()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QtConcurrent19TaskStartParametersD1Ev(
    QtConcurrent::TaskStartParameters *self) {
  delete self;
}

#endif  // !defined(Q_QDOC)
#endif  // !defined(QT_NO_CONCURRENT)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !defined(QT_NO_CONCURRENT)
#if !defined(Q_QDOC)

//  QtConcurrent::TaskStartParameters::TaskStartParameters()
extern "C" Q_DECL_EXPORT
QtConcurrent::TaskStartParameters *ritual_ZN12QtConcurrent19TaskStartParametersC1Ev() {
  return new QtConcurrent::TaskStartParameters();
}

//  QtConcurrent::TaskStartParameters::TaskStartParameters(const
//      QtConcurrent::TaskStartParameters &other)
extern "C" Q_DECL_EXPORT
QtConcurrent::TaskStartParameters *ritual_ZN12QtConcurrent19TaskStartParametersC1ERKS0_(
    const QtConcurrent::TaskStartParameters *other) {
  return new QtConcurrent::TaskStartParameters(*other);
}

//  reads the data member QThreadPool *
//      QtConcurrent::TaskStartParameters::threadPool
extern "C" Q_DECL_EXPORT
QThreadPool *ritual_get_12QtConcurrent19TaskStartParameters10threadPool(
    QtConcurrent::TaskStartParameters *self) {
  return self->threadPool;
}

//  writes the data member QThreadPool *
//      QtConcurrent::TaskStartParameters::threadPool
extern "C" Q_DECL_EXPORT
void ritual_set_12QtConcurrent19TaskStartParameters10threadPool(
    QtConcurrent::TaskStartParameters *self,
    QThreadPool *value) {
  self->threadPool = value;
}

//  reads the data member int QtConcurrent::TaskStartParameters::priority
extern "C" Q_DECL_EXPORT
int ritual_get_12QtConcurrent19TaskStartParameters8priority(
    QtConcurrent::TaskStartParameters *self) {
  return self->priority;
}

//  writes the data member int QtConcurrent::TaskStartParameters::priority
extern "C" Q_DECL_EXPORT
void ritual_set_12QtConcurrent19TaskStartParameters8priority(
    QtConcurrent::TaskStartParameters *self,
    int value) {
  self->priority = value;
}

#endif  // !defined(Q_QDOC)
#endif  // !defined(QT_NO_CONCURRENT)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if !defined(QT_NO_CONCURRENT)
#if !defined(Q_QDOC)

//  the QMetaType of QtConcurrent::TaskStartParameters, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QtConcurrent_TaskStartParameters() {
  return new QMetaType(QMetaType::fromType<QtConcurrent::TaskStartParameters>());
}

#endif  // !defined(Q_QDOC)
#endif  // !defined(QT_NO_CONCURRENT)
