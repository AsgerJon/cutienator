//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qfactoryloader_p.h, Qt 6.12.0.
//  Edited by hand on 2026-12-01: on Windows, where Qt's library
//  offers no QLibraryPrivate::release, which the members of
//  QFactoryLoader::Private call as they go, it is defined here, by
//  the one function of Qt's that offers it: QLibrary's destructor,
//  which is 'if (d) d->release();'. Qt's own release works on
//  Qt's store of libraries, data a copy of its code could not reach.
//  Kept as it is when the generator runs again.
#include <QtCore/qglobal.h>
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#if !defined(QT_NO_QOBJECT)
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/6.12.0/QtCore/private/qfactoryloader_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qbytearray.h>
#include <QtCore/qstring.h>
#include <QtCore/qlist.h>

#if defined(Q_OS_WIN) && QT_CONFIG(library)
#include <QtCore/qlibrary.h>

//  void QLibraryPrivate::release(), through QLibrary::~QLibrary(), see
//  the head of the file: a QLibrary given this as its d releases it.
inline void QLibraryPrivate::release() {
  QLibrary owner;
  owner.d = this;
}
#endif  // defined(Q_OS_WIN) && QT_CONFIG(library)

//  QFactoryLoader::Private *QFactoryLoader::Private::operator->()
extern "C" Q_DECL_EXPORT
QFactoryLoader::Private *ritual_ZN14QFactoryLoader7PrivateptEv(
    QFactoryLoader::Private *self) {
  return self->operator->();
}

//  const QFactoryLoader::Private *QFactoryLoader::Private::operator->()
//      const
extern "C" Q_DECL_EXPORT
const QFactoryLoader::Private *ritual_ZNK14QFactoryLoader7PrivateptEv(
    const QFactoryLoader::Private *self) {
  return self->operator->();
}

//  QFactoryLoader::Private::Private()
extern "C" Q_DECL_EXPORT
QFactoryLoader::Private *ritual_ZN14QFactoryLoader7PrivateC1Ev() {
  return new QFactoryLoader::Private();
}

//  reads the data member QByteArray QFactoryLoader::Private::iid
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_14QFactoryLoader7Private3iid(
    QFactoryLoader::Private *self) {
  return &self->iid;
}

//  writes the data member QByteArray QFactoryLoader::Private::iid
extern "C" Q_DECL_EXPORT
void ritual_set_14QFactoryLoader7Private3iid(
    QFactoryLoader::Private *self,
    const QByteArray *value) {
  self->iid = *value;
}

#if QT_CONFIG(library)
//  reads the data member QList<bool>
//      QFactoryLoader::Private::loadedLibraries
extern "C" Q_DECL_EXPORT
QList<bool> *ritual_get_14QFactoryLoader7Private15loadedLibraries(
    QFactoryLoader::Private *self) {
  return &self->loadedLibraries;
}
#endif  // QT_CONFIG(library)

#if QT_CONFIG(library)
//  writes the data member QList<bool>
//      QFactoryLoader::Private::loadedLibraries
extern "C" Q_DECL_EXPORT
void ritual_set_14QFactoryLoader7Private15loadedLibraries(
    QFactoryLoader::Private *self,
    const QList<bool> *value) {
  self->loadedLibraries = *value;
}
#endif  // QT_CONFIG(library)

#if QT_CONFIG(library)
//  reads the data member QString QFactoryLoader::Private::suffix
extern "C" Q_DECL_EXPORT
QString *ritual_get_14QFactoryLoader7Private6suffix(
    QFactoryLoader::Private *self) {
  return new QString(self->suffix);
}
#endif  // QT_CONFIG(library)

#if QT_CONFIG(library)
//  writes the data member QString QFactoryLoader::Private::suffix
extern "C" Q_DECL_EXPORT
void ritual_set_14QFactoryLoader7Private6suffix(
    QFactoryLoader::Private *self,
    const QString *value) {
  self->suffix = *value;
}
#endif  // QT_CONFIG(library)

#if QT_CONFIG(library)
//  reads the data member QString QFactoryLoader::Private::extraSearchPath
extern "C" Q_DECL_EXPORT
QString *ritual_get_14QFactoryLoader7Private15extraSearchPath(
    QFactoryLoader::Private *self) {
  return new QString(self->extraSearchPath);
}
#endif  // QT_CONFIG(library)

#if QT_CONFIG(library)
//  writes the data member QString QFactoryLoader::Private::extraSearchPath
extern "C" Q_DECL_EXPORT
void ritual_set_14QFactoryLoader7Private15extraSearchPath(
    QFactoryLoader::Private *self,
    const QString *value) {
  self->extraSearchPath = *value;
}
#endif  // QT_CONFIG(library)

#if QT_CONFIG(library)
//  reads the data member Qt::CaseSensitivity QFactoryLoader::Private::cs
extern "C" Q_DECL_EXPORT
Qt::CaseSensitivity ritual_get_14QFactoryLoader7Private2cs(
    QFactoryLoader::Private *self) {
  return self->cs;
}
#endif  // QT_CONFIG(library)

#if QT_CONFIG(library)
//  writes the data member Qt::CaseSensitivity QFactoryLoader::Private::cs
extern "C" Q_DECL_EXPORT
void ritual_set_14QFactoryLoader7Private2cs(
    QFactoryLoader::Private *self,
    Qt::CaseSensitivity value) {
  self->cs = value;
}
#endif  // QT_CONFIG(library)

#if QT_CONFIG(library)
//  reads the data member QLibrary::LoadHints
//      QFactoryLoader::Private::loadHints
extern "C" Q_DECL_EXPORT
int ritual_get_14QFactoryLoader7Private9loadHints(
    QFactoryLoader::Private *self) {
  return static_cast<int>(self->loadHints.toInt());
}
#endif  // QT_CONFIG(library)

#if QT_CONFIG(library)
//  writes the data member QLibrary::LoadHints
//      QFactoryLoader::Private::loadHints
extern "C" Q_DECL_EXPORT
void ritual_set_14QFactoryLoader7Private9loadHints(
    QFactoryLoader::Private *self,
    int value) {
  self->loadHints = QFlags<QLibrary::LoadHint>::fromInt(value);
}
#endif  // QT_CONFIG(library)

#endif  // !defined(QT_NO_QOBJECT)
