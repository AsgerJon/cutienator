//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qexception.h, Qt 6.12.0. Changes made here are lost, save
//  ritual_cute_exception_store_exception, for ExceptionStore.exception,
//  written by hand on 2026-12-06 and kept by hand; see
//  bin/dev_tooling/by_hand.txt.
#include <QtCore/qglobal.h>
#if QT_CONFIG(future)
#if QT_CONFIG(future)
#if !defined(QT_NO_EXCEPTIONS) || defined(Q_QDOC)
#include <QtCore/qexception.h>

//  void QtPrivate::ExceptionStore::setException(const QException &e)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QtPrivate14ExceptionStore12setExceptionERK10QException(
    QtPrivate::ExceptionStore *self,
    const QException *e) {
  self->setException(*e);
}

//  void QtPrivate::ExceptionStore::setException(std::exception_ptr e)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QtPrivate14ExceptionStore12setExceptionENSt15__exception_ptr13exception_ptrE(
    QtPrivate::ExceptionStore *self,
    const std::exception_ptr *e) {
  self->setException(*e);
}

//  bool QtPrivate::ExceptionStore::hasException() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK9QtPrivate14ExceptionStore12hasExceptionEv(
    const QtPrivate::ExceptionStore *self) {
  return self->hasException();
}

//  std::exception_ptr QtPrivate::ExceptionStore::exception() const
extern "C" Q_DECL_EXPORT
std::exception_ptr *ritual_ZNK9QtPrivate14ExceptionStore9exceptionEv(
    const QtPrivate::ExceptionStore *self) {
  return new std::exception_ptr(self->exception());
}

//  void QtPrivate::ExceptionStore::throwPossibleException()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QtPrivate14ExceptionStore22throwPossibleExceptionEv(
    QtPrivate::ExceptionStore *self) {
  self->throwPossibleException();
}

//  void QtPrivate::ExceptionStore::rethrowException() const
extern "C" Q_DECL_EXPORT
void ritual_ZNK9QtPrivate14ExceptionStore16rethrowExceptionEv(
    const QtPrivate::ExceptionStore *self) {
  self->rethrowException();
}

//  QtPrivate::ExceptionStore::~ExceptionStore()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QtPrivate14ExceptionStoreD1Ev(
    QtPrivate::ExceptionStore *self) {
  delete self;
}

//  a std::exception_ptr a ritual of QtPrivate::ExceptionStore gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QtPrivate_ExceptionStore__std_exception_ptr(
    std::exception_ptr *self) {
  delete self;
}

#endif  // !defined(QT_NO_EXCEPTIONS) || defined(Q_QDOC)
#endif  // QT_CONFIG(future)
#endif  // QT_CONFIG(future)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(future)
#if QT_CONFIG(future)
#if !defined(QT_NO_EXCEPTIONS) || defined(Q_QDOC)

//  QtPrivate::ExceptionStore::ExceptionStore()
extern "C" Q_DECL_EXPORT
QtPrivate::ExceptionStore *ritual_ZN9QtPrivate14ExceptionStoreC1Ev() {
  return new QtPrivate::ExceptionStore();
}

//  QtPrivate::ExceptionStore::ExceptionStore(const QtPrivate::ExceptionStore
//      &other)
extern "C" Q_DECL_EXPORT
QtPrivate::ExceptionStore *ritual_ZN9QtPrivate14ExceptionStoreC1ERKS0_(
    const QtPrivate::ExceptionStore *other) {
  return new QtPrivate::ExceptionStore(*other);
}

#endif  // !defined(QT_NO_EXCEPTIONS) || defined(Q_QDOC)
#endif  // QT_CONFIG(future)
#endif  // QT_CONFIG(future)

//  Added by hand on 2026-12-06, for ExceptionStore.exception: Qt's
//  'std::exception_ptr QtPrivate::ExceptionStore::exception() const'.
//  A std::exception_ptr is opened only by throwing it again, so it is
//  thrown here and caught at once: a QException is given as the copy
//  its 'clone' makes, of its own class, and any other exception in a
//  new QUnhandledException holding it, as Qt's QtConcurrent wraps an
//  exception that is no QException; nullptr where none is stored.
//  '*unhandled' says whether the address is of a QUnhandledException.

#if QT_CONFIG(future)
#if !defined(QT_NO_EXCEPTIONS) || defined(Q_QDOC)

extern "C" Q_DECL_EXPORT
void *ritual_cute_exception_store_exception(
    const QtPrivate::ExceptionStore *self,
    bool *unhandled) {
  *unhandled = false;
  const std::exception_ptr held = self->exception();
  if (!held)
    return nullptr;
  try {
    std::rethrow_exception(held);
  } catch (const QUnhandledException &stored) {
    *unhandled = true;
    return static_cast<void *>(stored.clone());
  } catch (const QException &stored) {
    return static_cast<void *>(stored.clone());
  } catch (...) {
    *unhandled = true;
    return static_cast<void *>(new QUnhandledException(held));
  }
  return nullptr;
}

#endif  // !defined(QT_NO_EXCEPTIONS) || defined(Q_QDOC)
#endif  // QT_CONFIG(future)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(future)
#if QT_CONFIG(future)
#if !defined(QT_NO_EXCEPTIONS) || defined(Q_QDOC)

//  the QMetaType of QtPrivate::ExceptionStore, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QtPrivate_ExceptionStore() {
  return new QMetaType(QMetaType::fromType<QtPrivate::ExceptionStore>());
}

#endif  // !defined(QT_NO_EXCEPTIONS) || defined(Q_QDOC)
#endif  // QT_CONFIG(future)
#endif  // QT_CONFIG(future)
