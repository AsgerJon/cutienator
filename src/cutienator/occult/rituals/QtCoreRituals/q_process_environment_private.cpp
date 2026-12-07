//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qprocess_p.h, Qt 6.12.0. Edited by hand on
//  2026-11-27: code taken from Qt's source no longer stands under
//  defined(Q_OS_LINUX), which Qt does not write there; its rituals no longer
//  stand under defined(Q_OS_LINUX), as the code taken from Qt they call no
//  longer does. Kept as it is when the generator runs again.
//  Edited by hand on 2026-12-05: ritual_get_ and ritual_set_ of
//  QProcessEnvironmentPrivate::vars spell the map type as Qt's own
//  QProcessEnvironmentPrivate::Map, so they compile on Windows, where
//  the key is QProcEnvKey and the value QString.
#include <QtCore/qglobal.h>
#include <QtCore/private/qglobal_p.h>
#if QT_CONFIG(processenvironment)
#if QT_CONFIG(processenvironment)
#include <QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qprocess_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qbytearray.h>
#if (QT_CONFIG(processenvironment)) || (!QT_CONFIG(process))
#include <QtCore/qprocess.h>
#endif
#include <QtCore/qlist.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qdebug.h>
#include <QtCore/qdir.h>
#include <QtCore/qscopedvaluerollback.h>
#include <QtCore/qprocess.h>
#include <QtCore/private/qprocess_p.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qdeadlinetimer.h>
#include <QtCore/qcoreapplication.h>
#if __has_include(<paths.h>)
#include <paths.h>
#endif
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from src/corelib/io/qprocess.cpp, line 78, as _ZN26QProcessEnvironmentPrivate8fromListERK5QListI7QStringE
inline QProcessEnvironment QProcessEnvironmentPrivate::fromList(const QStringList &list)
{
    QProcessEnvironment env;
    QStringList::ConstIterator it = list.constBegin(),
                              end = list.constEnd();
    for ( ; it != end; ++it) {
        const qsizetype pos = it->indexOf(u'=', 1);
        if (pos < 1)
            continue;

        QString value = it->mid(pos + 1);
        QString name = *it;
        name.truncate(pos);
        env.insert(name, value);
    }
    return env;
}

//  from src/corelib/io/qprocess.cpp, line 69, as _ZNK26QProcessEnvironmentPrivate6toListEv
inline QStringList QProcessEnvironmentPrivate::toList() const
{
    QStringList result;
    result.reserve(vars.size());
    for (auto it = vars.cbegin(), end = vars.cend(); it != end; ++it)
        result << nameToString(it.key()) + u'=' + valueToString(it.value());
    return result;
}

//  from src/corelib/io/qprocess.cpp, line 96, as _ZNK26QProcessEnvironmentPrivate4keysEv
inline QStringList QProcessEnvironmentPrivate::keys() const
{
    QStringList result;
    result.reserve(vars.size());
    auto it = vars.constBegin();
    const auto end = vars.constEnd();
    for ( ; it != end; ++it)
        result << nameToString(it.key());
    return result;
}

//  from src/corelib/io/qprocess.cpp, line 107, as _ZN26QProcessEnvironmentPrivate6insertERKS_
inline void QProcessEnvironmentPrivate::insert(const QProcessEnvironmentPrivate &other)
{
    auto it = other.vars.constBegin();
    const auto end = other.vars.constEnd();
    for ( ; it != end; ++it)
        vars.insert(it.key(), it.value());

#ifdef Q_OS_UNIX
    auto nit = other.nameMap.constBegin();
    const auto nend = other.nameMap.constEnd();
    for ( ; nit != nend; ++nit)
        nameMap.insert(nit.key(), nit.value());
#endif
}
//  -----------------------------------------------------------------------

#if !(defined(Q_OS_WIN))
//  Key QProcessEnvironmentPrivate::prepareName(const QString &name) const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZNK26QProcessEnvironmentPrivate11prepareNameERK7QString(
    const QProcessEnvironmentPrivate *self,
    const QString *name) {
  return new QByteArray(self->prepareName(*name));
}
#endif  // !(defined(Q_OS_WIN))

#if !(defined(Q_OS_WIN))
//  QString QProcessEnvironmentPrivate::nameToString(const Key &name) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK26QProcessEnvironmentPrivate12nameToStringERK10QByteArray(
    const QProcessEnvironmentPrivate *self,
    const QByteArray *name) {
  return new QString(self->nameToString(*name));
}
#endif  // !(defined(Q_OS_WIN))

#if !(defined(Q_OS_WIN))
//  Value QProcessEnvironmentPrivate::prepareValue(const QString &value)
//      const
extern "C" Q_DECL_EXPORT
QProcEnvValue *ritual_ZNK26QProcessEnvironmentPrivate12prepareValueERK7QString(
    const QProcessEnvironmentPrivate *self,
    const QString *value) {
  return new QProcEnvValue(self->prepareValue(*value));
}
#endif  // !(defined(Q_OS_WIN))

#if !(defined(Q_OS_WIN))
//  QString QProcessEnvironmentPrivate::valueToString(const Value &value)
//      const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK26QProcessEnvironmentPrivate13valueToStringERK13QProcEnvValue(
    const QProcessEnvironmentPrivate *self,
    const QProcEnvValue *value) {
  return new QString(self->valueToString(*value));
}
#endif  // !(defined(Q_OS_WIN))

#if !(defined(Q_OS_WIN))
//  QProcessEnvironmentPrivate::QProcessEnvironmentPrivate()
extern "C" Q_DECL_EXPORT
QProcessEnvironmentPrivate *ritual_ZN26QProcessEnvironmentPrivateC1Ev() {
  return new QProcessEnvironmentPrivate();
}
#endif  // !(defined(Q_OS_WIN))

#if !(defined(Q_OS_WIN))
//  QProcessEnvironmentPrivate::QProcessEnvironmentPrivate(const
//      QProcessEnvironmentPrivate &other)
extern "C" Q_DECL_EXPORT
QProcessEnvironmentPrivate *ritual_ZN26QProcessEnvironmentPrivateC1ERKS_(
    const QProcessEnvironmentPrivate *other) {
  return new QProcessEnvironmentPrivate(*other);
}
#endif  // !(defined(Q_OS_WIN))

//  QProcessEnvironment QProcessEnvironmentPrivate::fromList(const
//      QStringList &list)
extern "C" Q_DECL_EXPORT
QProcessEnvironment *ritual_ZN26QProcessEnvironmentPrivate8fromListERK5QListI7QStringE(
    const QList<QString> *list) {
  return new QProcessEnvironment(
      QProcessEnvironmentPrivate::fromList(
          *list));
}

//  QStringList QProcessEnvironmentPrivate::toList() const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZNK26QProcessEnvironmentPrivate6toListEv(
    const QProcessEnvironmentPrivate *self) {
  return new QList<QString>(self->toList());
}

//  QStringList QProcessEnvironmentPrivate::keys() const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZNK26QProcessEnvironmentPrivate4keysEv(
    const QProcessEnvironmentPrivate *self) {
  return new QList<QString>(self->keys());
}

//  void QProcessEnvironmentPrivate::insert(const QProcessEnvironmentPrivate
//      &other)
extern "C" Q_DECL_EXPORT
void ritual_ZN26QProcessEnvironmentPrivate6insertERKS_(
    QProcessEnvironmentPrivate *self,
    const QProcessEnvironmentPrivate *other) {
  self->insert(*other);
}

//  QProcessEnvironmentPrivate::~QProcessEnvironmentPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QProcessEnvironmentPrivateD1Ev(
    QProcessEnvironmentPrivate *self) {
  delete self;
}

#endif  // QT_CONFIG(processenvironment)
#endif  // QT_CONFIG(processenvironment)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(processenvironment)
#if QT_CONFIG(processenvironment)
#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>

#if defined(Q_OS_UNIX)
//  reads the data member NameHash QProcessEnvironmentPrivate::nameMap
extern "C" Q_DECL_EXPORT
QHash<QString, QByteArray> *ritual_get_26QProcessEnvironmentPrivate7nameMap(
    QProcessEnvironmentPrivate *self) {
  return &self->nameMap;
}
#endif  // defined(Q_OS_UNIX)

#if defined(Q_OS_UNIX)
//  writes the data member NameHash QProcessEnvironmentPrivate::nameMap
extern "C" Q_DECL_EXPORT
void ritual_set_26QProcessEnvironmentPrivate7nameMap(
    QProcessEnvironmentPrivate *self,
    const QHash<QString, QByteArray> *value) {
  self->nameMap = *value;
}
#endif  // defined(Q_OS_UNIX)

#endif  // QT_CONFIG(processenvironment)
#endif  // QT_CONFIG(processenvironment)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(processenvironment)
#if QT_CONFIG(processenvironment)

//  reads the data member Map QProcessEnvironmentPrivate::vars
//  (edited by hand on 2026-12-05: the type is spelled as Qt's own
//  QProcessEnvironmentPrivate::Map, which on Windows is
//  QMap<QProcEnvKey, QString>, not QMap<QByteArray, QProcEnvValue>)
extern "C" Q_DECL_EXPORT
QProcessEnvironmentPrivate::Map *ritual_get_26QProcessEnvironmentPrivate4vars(
    QProcessEnvironmentPrivate *self) {
  return &self->vars;
}

//  writes the data member Map QProcessEnvironmentPrivate::vars
extern "C" Q_DECL_EXPORT
void ritual_set_26QProcessEnvironmentPrivate4vars(
    QProcessEnvironmentPrivate *self,
    const QProcessEnvironmentPrivate::Map *value) {
  self->vars = *value;
}

#endif  // QT_CONFIG(processenvironment)
#endif  // QT_CONFIG(processenvironment)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(processenvironment)
#if QT_CONFIG(processenvironment)

//  the QMetaType of QProcessEnvironmentPrivate, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QProcessEnvironmentPrivate() {
  return new QMetaType(QMetaType::fromType<QProcessEnvironmentPrivate>());
}

#endif  // QT_CONFIG(processenvironment)
#endif  // QT_CONFIG(processenvironment)
