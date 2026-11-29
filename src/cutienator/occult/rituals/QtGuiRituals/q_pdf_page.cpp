//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qpdf_p.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtGui/qtguiglobal.h>
#include <QtGui/6.12.0/QtGui/private/qtguiglobal_p.h>
#if !defined(QT_NO_PDF)
#include <QtGui/6.12.0/QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/6.12.0/QtGui/private/qpdf_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qpdf_p.h>
#ifndef QT_NO_PDF
#include "qplatformdefs.h"
#include <QtGui/private/qcmyk_p.h>
#include <QtGui/private/qfont_p.h>
#include <QtGui/private/qmath_p.h>
#include <QtGui/private/qpainter_p.h>
#include <QtCore/qbuffer.h>
#include <QtCore/qcryptographichash.h>
#include <QtCore/qdatetime.h>
#include <QtCore/qdebug.h>
#include <QtCore/qfile.h>
#include <QtGui/qimagewriter.h>
#include <QtCore/qnumeric.h>
#include <QtCore/qtemporaryfile.h>
#include <QtCore/qtimezone.h>
#include <QtCore/quuid.h>
#include <QtCore/qxmlstream.h>
#include <cstdio>
#include <map>
#ifndef QT_NO_COMPRESS
#include <zlib.h>
#endif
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

using namespace Qt::StringLiterals;

//  from src/gui/painting/qpdf.cpp, line 193, as _ZN4QPdf10ByteStreamC2Eb
#if !defined(QT_NO_PDF)
namespace QPdf {
using namespace Qt::StringLiterals;
inline ByteStream::ByteStream(bool fileBacking)
            : dev(new QBuffer(&ba)),
            fileBackingEnabled(fileBacking),
            fileBackingActive(false),
            handleDirty(false)
    {
        dev->open(QIODevice::ReadWrite);
    }
}  // namespace QPdf
#endif  // !defined(QT_NO_PDF)

//  from src/gui/painting/qpdf.cpp, line 202, as _ZN4QPdf10ByteStreamD2Ev
#if !defined(QT_NO_PDF)
namespace QPdf {
using namespace Qt::StringLiterals;
inline ByteStream::~ByteStream()
    {
        delete dev;
    }
}  // namespace QPdf
#endif  // !defined(QT_NO_PDF)

//  from src/gui/painting/qpdf.cpp, line 749, as _ZN8QPdfPageC1Ev
#if !defined(QT_NO_PDF)
inline QPdfPage::QPdfPage()
    : QPdf::ByteStream(true) // Enable file backing
{
}
#endif  // !defined(QT_NO_PDF)
//  -----------------------------------------------------------------------

#if !defined(QT_NO_PDF)
//  QPdfPage::QPdfPage()
extern "C" Q_DECL_EXPORT
QPdfPage *ritual_ZN8QPdfPageC1Ev() {
  return new QPdfPage();
}
#endif  // !defined(QT_NO_PDF)

//  QPdfPage::~QPdfPage()
extern "C" Q_DECL_EXPORT
void ritual_ZN8QPdfPageD1Ev(QPdfPage *self) {
  delete self;
}

#endif  // !defined(QT_NO_PDF)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !defined(QT_NO_PDF)
#include <QtCore/qsize.h>
#include <QtCore/qlist.h>

//  QPdfPage::QPdfPage(const QPdfPage &other)
extern "C" Q_DECL_EXPORT
QPdfPage *ritual_ZN8QPdfPageC1ERKS_(const QPdfPage *other) {
  return new QPdfPage(*other);
}

//  reads the data member QList<uint> QPdfPage::images
extern "C" Q_DECL_EXPORT
QList<unsigned int> *ritual_get_8QPdfPage6images(QPdfPage *self) {
  return &self->images;
}

//  writes the data member QList<uint> QPdfPage::images
extern "C" Q_DECL_EXPORT
void ritual_set_8QPdfPage6images(
    QPdfPage *self,
    const QList<unsigned int> *value) {
  self->images = *value;
}

//  reads the data member QList<uint> QPdfPage::graphicStates
extern "C" Q_DECL_EXPORT
QList<unsigned int> *ritual_get_8QPdfPage13graphicStates(QPdfPage *self) {
  return &self->graphicStates;
}

//  writes the data member QList<uint> QPdfPage::graphicStates
extern "C" Q_DECL_EXPORT
void ritual_set_8QPdfPage13graphicStates(
    QPdfPage *self,
    const QList<unsigned int> *value) {
  self->graphicStates = *value;
}

//  reads the data member QList<uint> QPdfPage::patterns
extern "C" Q_DECL_EXPORT
QList<unsigned int> *ritual_get_8QPdfPage8patterns(QPdfPage *self) {
  return &self->patterns;
}

//  writes the data member QList<uint> QPdfPage::patterns
extern "C" Q_DECL_EXPORT
void ritual_set_8QPdfPage8patterns(
    QPdfPage *self,
    const QList<unsigned int> *value) {
  self->patterns = *value;
}

//  reads the data member QList<uint> QPdfPage::fonts
extern "C" Q_DECL_EXPORT
QList<unsigned int> *ritual_get_8QPdfPage5fonts(QPdfPage *self) {
  return &self->fonts;
}

//  writes the data member QList<uint> QPdfPage::fonts
extern "C" Q_DECL_EXPORT
void ritual_set_8QPdfPage5fonts(
    QPdfPage *self,
    const QList<unsigned int> *value) {
  self->fonts = *value;
}

//  reads the data member QList<uint> QPdfPage::annotations
extern "C" Q_DECL_EXPORT
QList<unsigned int> *ritual_get_8QPdfPage11annotations(QPdfPage *self) {
  return &self->annotations;
}

//  writes the data member QList<uint> QPdfPage::annotations
extern "C" Q_DECL_EXPORT
void ritual_set_8QPdfPage11annotations(
    QPdfPage *self,
    const QList<unsigned int> *value) {
  self->annotations = *value;
}

//  reads the data member QSize QPdfPage::pageSize
extern "C" Q_DECL_EXPORT
QSize *ritual_get_8QPdfPage8pageSize(QPdfPage *self) {
  return &self->pageSize;
}

//  writes the data member QSize QPdfPage::pageSize
extern "C" Q_DECL_EXPORT
void ritual_set_8QPdfPage8pageSize(QPdfPage *self, const QSize *value) {
  self->pageSize = *value;
}

#endif  // !defined(QT_NO_PDF)
