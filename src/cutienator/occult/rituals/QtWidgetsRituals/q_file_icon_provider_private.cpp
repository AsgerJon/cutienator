//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/6.12.0/QtWidgets/private/qfileiconprovider_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#include <QtWidgets/qfileiconprovider.h>
#include <QtWidgets/QtWidgets>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/private/qfileiconprovider_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qicon.h>
#include <QtCore/qfileinfo.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/qfileiconprovider.h>
#include <QtWidgets/private/qfileiconprovider_p.h>
#include <QtWidgets/qapplication.h>
#include <QtCore/qdir.h>
#include <QtGui/qpixmapcache.h>
#include <QtCore/private/qfunctions_p.h>
#include <QtGui/private/qguiapplication_p.h>
#include <QtGui/private/qicon_p.h>
#include <QtCore/private/qfilesystementry_p.h>
#include <QtGui/qpa/qplatformintegration.h>
#include <QtGui/qpa/qplatformservices.h>
#include <QtGui/qpa/qplatformtheme.h>
#if defined(Q_OS_WIN)
#  include <QtCore/qt_windows.h>
#  include <commctrl.h>
#  include <objbase.h>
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

//  from src/widgets/itemviews/qfileiconprovider.cpp, line 35, as _ZN24QFileIconProviderPrivateC1EP17QFileIconProvider
inline QFileIconProviderPrivate::QFileIconProviderPrivate(QFileIconProvider *q)
    : QAbstractFileIconProviderPrivate(q), homePath(QDir::home().absolutePath())
{
}

//  from src/widgets/itemviews/qfileiconprovider.cpp, line 40, as _ZNK24QFileIconProviderPrivate7getIconEN6QStyle14StandardPixmapE
inline QIcon QFileIconProviderPrivate::getIcon(QStyle::StandardPixmap name) const
{
    switch (name) {
    case QStyle::SP_FileIcon:
        if (file.isNull())
            file = QApplication::style()->standardIcon(name);
        return file;
    case QStyle::SP_FileLinkIcon:
        if (fileLink.isNull())
            fileLink = QApplication::style()->standardIcon(name);
        return fileLink;
    case QStyle::SP_DirIcon:
        if (directory.isNull())
            directory = QApplication::style()->standardIcon(name);
        return directory;
    case QStyle::SP_DirLinkIcon:
        if (directoryLink.isNull())
            directoryLink = QApplication::style()->standardIcon(name);
        return directoryLink;
    case QStyle::SP_DriveHDIcon:
        if (harddisk.isNull())
            harddisk = QApplication::style()->standardIcon(name);
        return harddisk;
    case QStyle::SP_DriveFDIcon:
        if (floppy.isNull())
            floppy = QApplication::style()->standardIcon(name);
        return floppy;
    case QStyle::SP_DriveCDIcon:
        if (cdrom.isNull())
            cdrom = QApplication::style()->standardIcon(name);
        return cdrom;
    case QStyle::SP_DriveNetIcon:
        if (network.isNull())
            network = QApplication::style()->standardIcon(name);
        return network;
    case QStyle::SP_ComputerIcon:
        if (computer.isNull())
            computer = QApplication::style()->standardIcon(name);
        return computer;
    case QStyle::SP_DesktopIcon:
        if (desktop.isNull())
            desktop = QApplication::style()->standardIcon(name);
        return desktop;
    case QStyle::SP_TrashIcon:
        if (trashcan.isNull())
            trashcan = QApplication::style()->standardIcon(name);
        return trashcan;
    case QStyle::SP_DirHomeIcon:
        if (home.isNull())
            home = QApplication::style()->standardIcon(name);
        return home;
    default:
        return QIcon();
    }
    return QIcon();
}

//  from src/widgets/itemviews/qfileiconprovider.cpp, line 140, as _ZNK24QFileIconProviderPrivate7getIconERK9QFileInfo
inline QIcon QFileIconProviderPrivate::getIcon(const QFileInfo &fi) const
{
    return getPlatformThemeIcon(fi);
}
//  -----------------------------------------------------------------------

//  QFileIconProvider *QFileIconProviderPrivate::q_func()
extern "C" Q_DECL_EXPORT
QFileIconProvider *ritual_ZN24QFileIconProviderPrivate6q_funcEv(
    QFileIconProviderPrivate *self) {
  return self->q_func();
}

//  const QFileIconProvider *QFileIconProviderPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QFileIconProvider *ritual_ZNK24QFileIconProviderPrivate6q_funcEv(
    const QFileIconProviderPrivate *self) {
  return self->q_func();
}

//  QFileIconProviderPrivate::QFileIconProviderPrivate(QFileIconProvider *q)
extern "C" Q_DECL_EXPORT
QFileIconProviderPrivate *ritual_ZN24QFileIconProviderPrivateC1EP17QFileIconProvider(
    QFileIconProvider *q) {
  return new QFileIconProviderPrivate(q);
}

//  QIcon QFileIconProviderPrivate::getIcon(QStyle::StandardPixmap name)
//      const
extern "C" Q_DECL_EXPORT
QIcon *ritual_ZNK24QFileIconProviderPrivate7getIconEN6QStyle14StandardPixmapE(
    const QFileIconProviderPrivate *self,
    QStyle::StandardPixmap name) {
  return new QIcon(self->getIcon(name));
}

//  QIcon QFileIconProviderPrivate::getIcon(const QFileInfo &fi) const
extern "C" Q_DECL_EXPORT
QIcon *ritual_ZNK24QFileIconProviderPrivate7getIconERK9QFileInfo(
    const QFileIconProviderPrivate *self,
    const QFileInfo *fi) {
  return new QIcon(self->getIcon(*fi));
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>

//  reads the data member const QString QFileIconProviderPrivate::homePath
extern "C" Q_DECL_EXPORT
QString *ritual_get_24QFileIconProviderPrivate8homePath(
    QFileIconProviderPrivate *self) {
  return new QString(self->homePath);
}

//  reads the data member QIcon QFileIconProviderPrivate::file
extern "C" Q_DECL_EXPORT
QIcon *ritual_get_24QFileIconProviderPrivate4file(
    QFileIconProviderPrivate *self) {
  return &self->file;
}

//  writes the data member QIcon QFileIconProviderPrivate::file
extern "C" Q_DECL_EXPORT
void ritual_set_24QFileIconProviderPrivate4file(
    QFileIconProviderPrivate *self,
    const QIcon *value) {
  self->file = *value;
}

//  reads the data member QIcon QFileIconProviderPrivate::fileLink
extern "C" Q_DECL_EXPORT
QIcon *ritual_get_24QFileIconProviderPrivate8fileLink(
    QFileIconProviderPrivate *self) {
  return &self->fileLink;
}

//  writes the data member QIcon QFileIconProviderPrivate::fileLink
extern "C" Q_DECL_EXPORT
void ritual_set_24QFileIconProviderPrivate8fileLink(
    QFileIconProviderPrivate *self,
    const QIcon *value) {
  self->fileLink = *value;
}

//  reads the data member QIcon QFileIconProviderPrivate::directory
extern "C" Q_DECL_EXPORT
QIcon *ritual_get_24QFileIconProviderPrivate9directory(
    QFileIconProviderPrivate *self) {
  return &self->directory;
}

//  writes the data member QIcon QFileIconProviderPrivate::directory
extern "C" Q_DECL_EXPORT
void ritual_set_24QFileIconProviderPrivate9directory(
    QFileIconProviderPrivate *self,
    const QIcon *value) {
  self->directory = *value;
}

//  reads the data member QIcon QFileIconProviderPrivate::directoryLink
extern "C" Q_DECL_EXPORT
QIcon *ritual_get_24QFileIconProviderPrivate13directoryLink(
    QFileIconProviderPrivate *self) {
  return &self->directoryLink;
}

//  writes the data member QIcon QFileIconProviderPrivate::directoryLink
extern "C" Q_DECL_EXPORT
void ritual_set_24QFileIconProviderPrivate13directoryLink(
    QFileIconProviderPrivate *self,
    const QIcon *value) {
  self->directoryLink = *value;
}

//  reads the data member QIcon QFileIconProviderPrivate::harddisk
extern "C" Q_DECL_EXPORT
QIcon *ritual_get_24QFileIconProviderPrivate8harddisk(
    QFileIconProviderPrivate *self) {
  return &self->harddisk;
}

//  writes the data member QIcon QFileIconProviderPrivate::harddisk
extern "C" Q_DECL_EXPORT
void ritual_set_24QFileIconProviderPrivate8harddisk(
    QFileIconProviderPrivate *self,
    const QIcon *value) {
  self->harddisk = *value;
}

//  reads the data member QIcon QFileIconProviderPrivate::floppy
extern "C" Q_DECL_EXPORT
QIcon *ritual_get_24QFileIconProviderPrivate6floppy(
    QFileIconProviderPrivate *self) {
  return &self->floppy;
}

//  writes the data member QIcon QFileIconProviderPrivate::floppy
extern "C" Q_DECL_EXPORT
void ritual_set_24QFileIconProviderPrivate6floppy(
    QFileIconProviderPrivate *self,
    const QIcon *value) {
  self->floppy = *value;
}

//  reads the data member QIcon QFileIconProviderPrivate::cdrom
extern "C" Q_DECL_EXPORT
QIcon *ritual_get_24QFileIconProviderPrivate5cdrom(
    QFileIconProviderPrivate *self) {
  return &self->cdrom;
}

//  writes the data member QIcon QFileIconProviderPrivate::cdrom
extern "C" Q_DECL_EXPORT
void ritual_set_24QFileIconProviderPrivate5cdrom(
    QFileIconProviderPrivate *self,
    const QIcon *value) {
  self->cdrom = *value;
}

//  reads the data member QIcon QFileIconProviderPrivate::ram
extern "C" Q_DECL_EXPORT
QIcon *ritual_get_24QFileIconProviderPrivate3ram(
    QFileIconProviderPrivate *self) {
  return &self->ram;
}

//  writes the data member QIcon QFileIconProviderPrivate::ram
extern "C" Q_DECL_EXPORT
void ritual_set_24QFileIconProviderPrivate3ram(
    QFileIconProviderPrivate *self,
    const QIcon *value) {
  self->ram = *value;
}

//  reads the data member QIcon QFileIconProviderPrivate::network
extern "C" Q_DECL_EXPORT
QIcon *ritual_get_24QFileIconProviderPrivate7network(
    QFileIconProviderPrivate *self) {
  return &self->network;
}

//  writes the data member QIcon QFileIconProviderPrivate::network
extern "C" Q_DECL_EXPORT
void ritual_set_24QFileIconProviderPrivate7network(
    QFileIconProviderPrivate *self,
    const QIcon *value) {
  self->network = *value;
}

//  reads the data member QIcon QFileIconProviderPrivate::computer
extern "C" Q_DECL_EXPORT
QIcon *ritual_get_24QFileIconProviderPrivate8computer(
    QFileIconProviderPrivate *self) {
  return &self->computer;
}

//  writes the data member QIcon QFileIconProviderPrivate::computer
extern "C" Q_DECL_EXPORT
void ritual_set_24QFileIconProviderPrivate8computer(
    QFileIconProviderPrivate *self,
    const QIcon *value) {
  self->computer = *value;
}

//  reads the data member QIcon QFileIconProviderPrivate::desktop
extern "C" Q_DECL_EXPORT
QIcon *ritual_get_24QFileIconProviderPrivate7desktop(
    QFileIconProviderPrivate *self) {
  return &self->desktop;
}

//  writes the data member QIcon QFileIconProviderPrivate::desktop
extern "C" Q_DECL_EXPORT
void ritual_set_24QFileIconProviderPrivate7desktop(
    QFileIconProviderPrivate *self,
    const QIcon *value) {
  self->desktop = *value;
}

//  reads the data member QIcon QFileIconProviderPrivate::trashcan
extern "C" Q_DECL_EXPORT
QIcon *ritual_get_24QFileIconProviderPrivate8trashcan(
    QFileIconProviderPrivate *self) {
  return &self->trashcan;
}

//  writes the data member QIcon QFileIconProviderPrivate::trashcan
extern "C" Q_DECL_EXPORT
void ritual_set_24QFileIconProviderPrivate8trashcan(
    QFileIconProviderPrivate *self,
    const QIcon *value) {
  self->trashcan = *value;
}

//  reads the data member QIcon QFileIconProviderPrivate::generic
extern "C" Q_DECL_EXPORT
QIcon *ritual_get_24QFileIconProviderPrivate7generic(
    QFileIconProviderPrivate *self) {
  return &self->generic;
}

//  writes the data member QIcon QFileIconProviderPrivate::generic
extern "C" Q_DECL_EXPORT
void ritual_set_24QFileIconProviderPrivate7generic(
    QFileIconProviderPrivate *self,
    const QIcon *value) {
  self->generic = *value;
}

//  reads the data member QIcon QFileIconProviderPrivate::home
extern "C" Q_DECL_EXPORT
QIcon *ritual_get_24QFileIconProviderPrivate4home(
    QFileIconProviderPrivate *self) {
  return &self->home;
}

//  writes the data member QIcon QFileIconProviderPrivate::home
extern "C" Q_DECL_EXPORT
void ritual_set_24QFileIconProviderPrivate4home(
    QFileIconProviderPrivate *self,
    const QIcon *value) {
  self->home = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QFileIconProviderPrivate, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QFileIconProviderPrivate() {
  return new QMetaType(QMetaType::fromType<QFileIconProviderPrivate>());
}
