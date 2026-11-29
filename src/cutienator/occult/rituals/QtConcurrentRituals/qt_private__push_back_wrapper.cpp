//  Written by dev_tooling.RitualGenerator from the records of
//  QtConcurrent/qtconcurrentfunctionwrappers.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtConcurrent/qtconcurrent_global.h>
#if !defined(QT_NO_CONCURRENT) || defined(Q_QDOC)
#include <QtConcurrent/qtconcurrentfunctionwrappers.h>

//  QtPrivate::PushBackWrapper::~PushBackWrapper()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QtPrivate15PushBackWrapperD1Ev(
    QtPrivate::PushBackWrapper *self) {
  delete self;
}

#endif  // !defined(QT_NO_CONCURRENT) || defined(Q_QDOC)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !defined(QT_NO_CONCURRENT) || defined(Q_QDOC)

//  QtPrivate::PushBackWrapper::PushBackWrapper()
extern "C" Q_DECL_EXPORT
QtPrivate::PushBackWrapper *ritual_ZN9QtPrivate15PushBackWrapperC1Ev() {
  return new QtPrivate::PushBackWrapper();
}

//  QtPrivate::PushBackWrapper::PushBackWrapper(const
//      QtPrivate::PushBackWrapper &other)
extern "C" Q_DECL_EXPORT
QtPrivate::PushBackWrapper *ritual_ZN9QtPrivate15PushBackWrapperC1ERKS0_(
    const QtPrivate::PushBackWrapper *other) {
  return new QtPrivate::PushBackWrapper(*other);
}

#endif  // !defined(QT_NO_CONCURRENT) || defined(Q_QDOC)
