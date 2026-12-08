//  Written by dev_tooling.RitualGenerator from the records of
//  QtConcurrent/qtconcurrentrunbase.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtConcurrent/qtconcurrent_global.h>
#if !defined(QT_NO_CONCURRENT)
#if !defined(Q_QDOC)
#include <QtConcurrent/qtconcurrentrunbase.h>
#include <QtCore/qmetatype.h>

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

//  QtConcurrent::TaskStartParameters::~TaskStartParameters()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QtConcurrent19TaskStartParametersD1Ev(
    QtConcurrent::TaskStartParameters *self) {
  delete self;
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

//  the QMetaType of QtConcurrent::TaskStartParameters, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QtConcurrent_TaskStartParameters() {
  return new QMetaType(QMetaType::fromType<QtConcurrent::TaskStartParameters>());
}

#endif  // !defined(Q_QDOC)
#endif  // !defined(QT_NO_CONCURRENT)
