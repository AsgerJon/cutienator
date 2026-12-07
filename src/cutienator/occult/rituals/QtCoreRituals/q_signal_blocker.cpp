//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qobject.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qglobal.h>
#if !defined(QT_NO_QOBJECT)
#include <QtCore/qobject.h>

//  QSignalBlocker::QSignalBlocker(QObject *o)
extern "C" Q_DECL_EXPORT
QSignalBlocker *ritual_ZN14QSignalBlockerC1EP7QObject(QObject *o) {
  return new QSignalBlocker(o);
}

//  QSignalBlocker::QSignalBlocker(QObject &o)
extern "C" Q_DECL_EXPORT
QSignalBlocker *ritual_ZN14QSignalBlockerC1ER7QObject(QObject *o) {
  return new QSignalBlocker(*o);
}

//  QSignalBlocker::~QSignalBlocker()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QSignalBlockerD1Ev(QSignalBlocker *self) {
  delete self;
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
  return &(self->operator=(std::move(*other)));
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
}

//  void QSignalBlocker::dismiss()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QSignalBlocker7dismissEv(QSignalBlocker *self) {
  self->dismiss();
}

#endif  // !defined(QT_NO_QOBJECT)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !defined(QT_NO_QOBJECT)

//  reads the data member QObject * QSignalBlocker::m_o
extern "C" Q_DECL_EXPORT
QObject *ritual_get_14QSignalBlocker3m_o(QSignalBlocker *self) {
  return self->m_o;
}

//  writes the data member QObject * QSignalBlocker::m_o
extern "C" Q_DECL_EXPORT
void ritual_set_14QSignalBlocker3m_o(QSignalBlocker *self, QObject *value) {
  self->m_o = value;
}

//  reads the data member bool QSignalBlocker::m_blocked
extern "C" Q_DECL_EXPORT
bool ritual_get_14QSignalBlocker9m_blocked(QSignalBlocker *self) {
  return self->m_blocked;
}

//  writes the data member bool QSignalBlocker::m_blocked
extern "C" Q_DECL_EXPORT
void ritual_set_14QSignalBlocker9m_blocked(
    QSignalBlocker *self,
    bool value) {
  self->m_blocked = value;
}

//  reads the data member bool QSignalBlocker::m_inhibited
extern "C" Q_DECL_EXPORT
bool ritual_get_14QSignalBlocker11m_inhibited(QSignalBlocker *self) {
  return self->m_inhibited;
}

//  writes the data member bool QSignalBlocker::m_inhibited
extern "C" Q_DECL_EXPORT
void ritual_set_14QSignalBlocker11m_inhibited(
    QSignalBlocker *self,
    bool value) {
  self->m_inhibited = value;
}

#endif  // !defined(QT_NO_QOBJECT)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if !defined(QT_NO_QOBJECT)

//  the QMetaType of QSignalBlocker, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSignalBlocker() {
  return new QMetaType(QMetaType::fromType<QSignalBlocker>());
}

#endif  // !defined(QT_NO_QOBJECT)
