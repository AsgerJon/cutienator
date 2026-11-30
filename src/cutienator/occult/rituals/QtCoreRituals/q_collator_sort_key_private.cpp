//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qcollator_p.h, Qt 6.12.0. Edited by hand on
//  2026-11-30: the getter and setter of 'm_key' take its type on each
//  system: a QByteArray with ICU and on Windows, a list of numbers on macOS
//  (QList<UCCollationValue>) and on Unix without ICU, given as the bytes of
//  its numbers. Kept as it is when the generator runs again.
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
#include <cstring>

//  reads the data member CollatorKeyType QCollatorSortKeyPrivate::m_key
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_23QCollatorSortKeyPrivate5m_key(
    QCollatorSortKeyPrivate *self) {
  return new QByteArray([](const auto &member) -> QByteArray {
    using Key = std::decay_t<decltype(member)>;
    if constexpr (std::is_same_v<Key, QByteArray>) {
      return member;
    } else {
      //  a list of numbers, as on macOS (QList<UCCollationValue>) and
      //  on Unix without ICU (QList<wchar_t>): the bytes of its numbers
      using Value = typename Key::value_type;
      return QByteArray(reinterpret_cast<const char *>(member.constData()),
                        member.size() * qsizetype(sizeof(Value)));
    }
  }(self->m_key));
}

//  writes the data member CollatorKeyType QCollatorSortKeyPrivate::m_key
extern "C" Q_DECL_EXPORT
void ritual_set_23QCollatorSortKeyPrivate5m_key(
    QCollatorSortKeyPrivate *self,
    const QByteArray *value) {
  [](auto &member, const QByteArray &bytes) {
    using Key = std::decay_t<decltype(member)>;
    if constexpr (std::is_same_v<Key, QByteArray>) {
      member = bytes;
    } else {
      //  a list of numbers, made of the bytes the getter gives
      using Value = typename Key::value_type;
      Key key(bytes.size() / qsizetype(sizeof(Value)));
      std::memcpy(key.data(), bytes.constData(),
                  size_t(key.size()) * sizeof(Value));
      member = std::move(key);
    }
  }(self->m_key, *value);
}
