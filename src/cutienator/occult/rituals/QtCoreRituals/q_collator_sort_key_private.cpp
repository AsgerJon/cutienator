//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qcollator_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/6.12.0/QtCore/private/qcollator_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QCollatorSortKeyPrivate::QCollatorSortKeyPrivate(CollatorKeyType &&list)
extern "C" Q_DECL_EXPORT
QCollatorSortKeyPrivate *ritual_ZN23QCollatorSortKeyPrivateC1EO10QByteArray(
    CollatorKeyType *list) {
  return new QCollatorSortKeyPrivate(std::move(*list));
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qbytearray.h>

//  reads the data member CollatorKeyType QCollatorSortKeyPrivate::m_key
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_23QCollatorSortKeyPrivate5m_key(
    QCollatorSortKeyPrivate *self) {
  return new QByteArray([](const auto &member) -> QByteArray {
    if constexpr (std::is_same_v<
        std::decay_t<decltype(member)>, QByteArray>) {
      return member;
    } else {
      return member.toQByteArray();
    }
  }(self->m_key));
}

//  writes the data member CollatorKeyType QCollatorSortKeyPrivate::m_key
extern "C" Q_DECL_EXPORT
void ritual_set_23QCollatorSortKeyPrivate5m_key(
    QCollatorSortKeyPrivate *self,
    const QByteArray *value) {
  self->m_key = decltype(self->m_key)(*value);
}
