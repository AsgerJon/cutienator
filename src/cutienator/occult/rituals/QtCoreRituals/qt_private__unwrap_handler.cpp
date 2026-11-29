//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qfuture_impl.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qglobal.h>
#if QT_CONFIG(future)
#include <QtCore/qfuture.h>

//  QtPrivate::UnwrapHandler::~UnwrapHandler()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QtPrivate13UnwrapHandlerD1Ev(QtPrivate::UnwrapHandler *self) {
  delete self;
}

#endif  // QT_CONFIG(future)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(future)

//  QtPrivate::UnwrapHandler::UnwrapHandler()
extern "C" Q_DECL_EXPORT
QtPrivate::UnwrapHandler *ritual_ZN9QtPrivate13UnwrapHandlerC1Ev() {
  return new QtPrivate::UnwrapHandler();
}

//  QtPrivate::UnwrapHandler::UnwrapHandler(const QtPrivate::UnwrapHandler
//      &other)
extern "C" Q_DECL_EXPORT
QtPrivate::UnwrapHandler *ritual_ZN9QtPrivate13UnwrapHandlerC1ERKS0_(
    const QtPrivate::UnwrapHandler *other) {
  return new QtPrivate::UnwrapHandler(*other);
}

#endif  // QT_CONFIG(future)
