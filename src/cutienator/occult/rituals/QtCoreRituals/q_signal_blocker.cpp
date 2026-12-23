//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qobject.h, Qt 6.12.0. Edited by hand on 2026-12-23 (the ledger's
//  P248): what cute_quiet_rows.cpp is told as signals are blocked and open
//  again. Kept as it is when the generator runs again.
#include <QtCore/qglobal.h>
#if !defined(QT_NO_QOBJECT)
#include <QtCore/qobject.h>
#include <QtCore/qmetatype.h>

//  By hand on 2026-12-23: the signals of an object are blocked next, and
//  those of some object may be open again; see cute_quiet_rows.cpp.
extern "C" void ritual_cute_rows_close(QObject *object);
void cuteRowsOpened();

//  QSignalBlocker::QSignalBlocker(QObject *o)
extern "C" Q_DECL_EXPORT
QSignalBlocker *ritual_ZN14QSignalBlockerC1EP7QObject(QObject *o) {
  ritual_cute_rows_close(o);
  return new QSignalBlocker(o);
}

//  QSignalBlocker::QSignalBlocker(QObject &o)
extern "C" Q_DECL_EXPORT
QSignalBlocker *ritual_ZN14QSignalBlockerC1ER7QObject(QObject *o) {
  ritual_cute_rows_close(o);
  return new QSignalBlocker(*o);
}

//  QSignalBlocker::~QSignalBlocker()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QSignalBlockerD1Ev(QSignalBlocker *self) {
  delete self;
  cuteRowsOpened();
}

//  QSignalBlocker::QSignalBlocker(QSignalBlocker &&other)
extern "C" Q_DECL_EXPORT
QSignalBlocker *ritual_ZN14QSignalBlockerC1EOS_(QSignalBlocker *other) {
  return new QSignalBlocker(std::move(*other));
}

//  QSignalBlocker &QSignalBlocker::operator=(QSignalBlocker &&other)
extern "C" Q_DECL_EXPORT
QSignalBlocker *ritual_ZN14QSignalBlockeraSEOS_(
    QSignalBlocker *self,
    QSignalBlocker *other) {
  self->operator=(std::move(*other));
  cuteRowsOpened();
  return self;
}

//  void QSignalBlocker::reblock()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QSignalBlocker7reblockEv(QSignalBlocker *self) {
  self->reblock();
}

//  void QSignalBlocker::unblock()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QSignalBlocker7unblockEv(QSignalBlocker *self) {
  self->unblock();
  cuteRowsOpened();
}

//  void QSignalBlocker::dismiss()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QSignalBlocker7dismissEv(QSignalBlocker *self) {
  self->dismiss();
}

//  the QMetaType of QSignalBlocker, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSignalBlocker() {
  return new QMetaType(QMetaType::fromType<QSignalBlocker>());
}

#endif  // !defined(QT_NO_QOBJECT)
