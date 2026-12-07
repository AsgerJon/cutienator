//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qexception.h, Qt 6.12.0. Changes made here are lost, save
//  ritual_cute_unhandled_exception_kind and
//  ritual_cute_unhandled_exception_what, at the end of the file, for
//  QUnhandledException.exception, written by hand on 2026-12-06 and kept
//  by hand; see bin/dev_tooling/by_hand.txt.
#include <QtCore/qglobal.h>
#if QT_CONFIG(future)
#if QT_CONFIG(future)
#if !defined(QT_NO_EXCEPTIONS) || defined(Q_QDOC)
#include <QtCore/qexception.h>

//  QUnhandledException::QUnhandledException(std::exception_ptr exception)
extern "C" Q_DECL_EXPORT
QUnhandledException *ritual_ZN19QUnhandledExceptionC1ENSt15__exception_ptr13exception_ptrE(
    const std::exception_ptr *exception) {
  return new QUnhandledException(*exception);
}

//  QUnhandledException::~QUnhandledException()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QUnhandledExceptionD1Ev(QUnhandledException *self) {
  delete self;
}

//  QUnhandledException::QUnhandledException(QUnhandledException &&other)
extern "C" Q_DECL_EXPORT
QUnhandledException *ritual_ZN19QUnhandledExceptionC1EOS_(
    QUnhandledException *other) {
  return new QUnhandledException(std::move(*other));
}

//  QUnhandledException::QUnhandledException(const QUnhandledException
//      &other)
extern "C" Q_DECL_EXPORT
QUnhandledException *ritual_ZN19QUnhandledExceptionC1ERKS_(
    const QUnhandledException *other) {
  return new QUnhandledException(*other);
}

//  void QUnhandledException::swap(QUnhandledException &other)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QUnhandledException4swapERS_(
    QUnhandledException *self,
    QUnhandledException *other) {
  self->swap(*other);
}

//  QUnhandledException &QUnhandledException::operator=(QUnhandledException
//      &&other)
extern "C" Q_DECL_EXPORT
QUnhandledException *ritual_ZN19QUnhandledExceptionaSEOS_(
    QUnhandledException *self,
    QUnhandledException *other) {
  return &(self->operator=(std::move(*other)));
}

//  QUnhandledException &QUnhandledException::operator=(const
//      QUnhandledException &other)
extern "C" Q_DECL_EXPORT
QUnhandledException *ritual_ZN19QUnhandledExceptionaSERKS_(
    QUnhandledException *self,
    const QUnhandledException *other) {
  return &(self->operator=(*other));
}

//  void QUnhandledException::raise() const
extern "C" Q_DECL_EXPORT
void ritual_ZNK19QUnhandledException5raiseEv(
    const QUnhandledException *self) {
  self->raise();
}

//  QUnhandledException *QUnhandledException::clone() const
extern "C" Q_DECL_EXPORT
QUnhandledException *ritual_ZNK19QUnhandledException5cloneEv(
    const QUnhandledException *self) {
  return self->clone();
}

//  std::exception_ptr QUnhandledException::exception() const
extern "C" Q_DECL_EXPORT
std::exception_ptr *ritual_ZNK19QUnhandledException9exceptionEv(
    const QUnhandledException *self) {
  return new std::exception_ptr(self->exception());
}

//  a std::exception_ptr a ritual of QUnhandledException gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QUnhandledException__std_exception_ptr(
    std::exception_ptr *self) {
  delete self;
}

//  Added by hand on 2026-12-06, for QUnhandledException.exception: what
//  the std::exception_ptr Qt's 'std::exception_ptr
//  QUnhandledException::exception() const' gives holds: 0 for nothing, 1
//  for an exception of a class built on std::exception, 2 for anything
//  else C++ threw. An exception of C++ is no object Python can hold, and
//  the only way C++ has to look into a std::exception_ptr is to throw
//  what it holds again and catch it, which is done here, inside the
//  ritual: nothing thrown leaves it.
extern "C" Q_DECL_EXPORT
int ritual_cute_unhandled_exception_kind(const QUnhandledException *self) {
  const std::exception_ptr held = self->exception();
  if (!held)
    return 0;
  try {
    std::rethrow_exception(held);
  } catch (const std::exception &) {
    return 1;
  } catch (...) {
    return 2;
  }
}

//  Added by hand on 2026-12-06, for QUnhandledException.exception: the
//  words 'what()' gives of the exception the std::exception_ptr of
//  QUnhandledException::exception() holds, read as UTF-8, or an empty
//  text where it holds nothing or no std::exception. They are copied
//  inside the catch: throwing again may make a copy of the exception,
//  which goes at the end of the catch, and its words with it.
extern "C" Q_DECL_EXPORT
QString *ritual_cute_unhandled_exception_what(
    const QUnhandledException *self) {
  const std::exception_ptr held = self->exception();
  if (!held)
    return new QString();
  try {
    std::rethrow_exception(held);
  } catch (const std::exception &thrown) {
    return new QString(QString::fromUtf8(thrown.what()));
  } catch (...) {
    return new QString();
  }
}

#endif  // !defined(QT_NO_EXCEPTIONS) || defined(Q_QDOC)
#endif  // QT_CONFIG(future)
#endif  // QT_CONFIG(future)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(future)
#if QT_CONFIG(future)
#if !defined(QT_NO_EXCEPTIONS) || defined(Q_QDOC)

//  the QMetaType of QUnhandledException, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QUnhandledException() {
  return new QMetaType(QMetaType::fromType<QUnhandledException>());
}

#endif  // !defined(QT_NO_EXCEPTIONS) || defined(Q_QDOC)
#endif  // QT_CONFIG(future)
#endif  // QT_CONFIG(future)
