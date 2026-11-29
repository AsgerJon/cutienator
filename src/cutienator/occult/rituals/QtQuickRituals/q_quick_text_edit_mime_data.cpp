//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qquicktextcontrol_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQuick/6.12.0/QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/6.12.0/QtQuick/private/qquicktextcontrol_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qtextdocumentfragment.h>
#include <QtCore/qstring.h>
#include <QtCore/qmetatype.h>
#include <QtCore/qvariant.h>
#include <QtCore/qlist.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qquicktextcontrol_p.h>
#include <QtQuick/private/qquicktextcontrol_p_p.h>
#ifndef QT_NO_TEXTCONTROL
#include <QtCore/qcoreapplication.h>
#include <QtGui/qfont.h>
#include <QtGui/qfontmetrics.h>
#include <QtGui/qevent.h>
#include <QtCore/qdebug.h>
#include <QtGui/qclipboard.h>
#include <QtCore/qtimer.h>
#include <QtGui/qinputmethod.h>
#include <QtGui/private/qtextdocumentlayout_p.h>
#include <QtGui/private/qabstracttextdocumentlayout_p.h>
#include <QtGui/qtextdocument.h>
#include <QtGui/private/qtextdocument_p.h>
#include <QtGui/qtextlist.h>
#include <QtGui/qtextdocumentwriter.h>
#include <QtGui/private/qtextcursor_p.h>
#include <QtCore/qloggingcategory.h>
#include <QtGui/qtextformat.h>
#include <QtGui/qtransform.h>
#include <QtCore/qdatetime.h>
#include <QtCore/qbuffer.h>
#include <QtGui/qguiapplication.h>
#include <limits.h>
#include <QtGui/qtexttable.h>
#include <QtCore/qvariant.h>
#include <QtCore/qurl.h>
#include <QtGui/qstylehints.h>
#include <QtCore/qmetaobject.h>
#include <QtQml/private/qqmlglobal_p.h>
#include <QtQuick/private/qquickdeliveryagent_p_p.h>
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

//  from ../qtdeclarative/src/quick/items/qquicktextcontrol.cpp, line 1902, as _ZNK22QQuickTextEditMimeData7formatsEv
#if !defined(QT_NO_TEXTCONTROL)
inline QStringList QQuickTextEditMimeData::formats() const
{
    if (!fragment.isEmpty())
        return QStringList() << QString::fromLatin1("text/plain") << QString::fromLatin1("text/html")
#if QT_CONFIG(textodfwriter)
            << QString::fromLatin1("application/vnd.oasis.opendocument.text")
#endif
        ;
    else
        return QMimeData::formats();
}
#endif  // !defined(QT_NO_TEXTCONTROL)

//  from ../qtdeclarative/src/quick/items/qquicktextcontrol.cpp, line 1914, as _ZNK22QQuickTextEditMimeData12retrieveDataERK7QString9QMetaType
#if !defined(QT_NO_TEXTCONTROL)
inline QVariant QQuickTextEditMimeData::retrieveData(const QString &mimeType, QMetaType type) const
{
    if (!fragment.isEmpty())
        setup();
    return QMimeData::retrieveData(mimeType, type);
}
#endif  // !defined(QT_NO_TEXTCONTROL)

//  from ../qtdeclarative/src/quick/items/qquicktextcontrol.cpp, line 1921, as _ZNK22QQuickTextEditMimeData5setupEv
#if !defined(QT_NO_TEXTCONTROL)
inline void QQuickTextEditMimeData::setup() const
{
    QQuickTextEditMimeData *that = const_cast<QQuickTextEditMimeData *>(this);
#if QT_CONFIG(texthtmlparser)
    that->setData(QLatin1String("text/html"), fragment.toHtml().toUtf8());
#endif
#if QT_CONFIG(textodfwriter)
    {
        QBuffer buffer;
        QTextDocumentWriter writer(&buffer, "ODF");
        writer.write(fragment);
        buffer.close();
        that->setData(QLatin1String("application/vnd.oasis.opendocument.text"), buffer.data());
    }
#endif
    that->setText(fragment.toPlainText());
    fragment = QTextDocumentFragment();
}
#endif  // !defined(QT_NO_TEXTCONTROL)
//  -----------------------------------------------------------------------

//  Only a class built on QQuickTextEditMimeData may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQQuickTextEditMimeData : QQuickTextEditMimeData {
  using QQuickTextEditMimeData::retrieveData;
};

#if !defined(QT_NO_TEXTCONTROL)
//  QQuickTextEditMimeData::QQuickTextEditMimeData(const
//      QTextDocumentFragment &aFragment)
extern "C" Q_DECL_EXPORT
QQuickTextEditMimeData *ritual_ZN22QQuickTextEditMimeDataC1ERK21QTextDocumentFragment(
    const QTextDocumentFragment *aFragment) {
  return new QQuickTextEditMimeData(*aFragment);
}
#endif  // !defined(QT_NO_TEXTCONTROL)

//  QStringList QQuickTextEditMimeData::formats() const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZNK22QQuickTextEditMimeData7formatsEv(
    const QQuickTextEditMimeData *self) {
  return new QList<QString>(self->formats());
}

//  QVariant QQuickTextEditMimeData::retrieveData(const QString &mimeType,
//      QMetaType type) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK22QQuickTextEditMimeData12retrieveDataERK7QString9QMetaType(
    const QQuickTextEditMimeData *self,
    const QString *mimeType,
    const QMetaType *type) {
  return new QVariant(self->retrieveData(*mimeType, *type));
}

#if !defined(QT_NO_TEXTCONTROL)
//  void QQuickTextEditMimeData::setup() const
extern "C" Q_DECL_EXPORT
void ritual_ZNK22QQuickTextEditMimeData5setupEv(
    const QQuickTextEditMimeData *self) {
  self->setup();
}
#endif  // !defined(QT_NO_TEXTCONTROL)

#if !defined(QT_NO_TEXTCONTROL)
//  QVariant QQuickTextEditMimeData::retrieveData(const QString &mimeType,
//      QMetaType type) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_own_ZNK22QQuickTextEditMimeData12retrieveDataERK7QString9QMetaType(
    const QQuickTextEditMimeData *self,
    const QString *mimeType,
    const QMetaType *type) {
  return new QVariant(
      static_cast<const OwnQQuickTextEditMimeData *>(self)->OwnQQuickTextEditMimeData::retrieveData(
          *mimeType,
          *type));
}
#endif  // !defined(QT_NO_TEXTCONTROL)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QTextDocumentFragment
//      QQuickTextEditMimeData::fragment
extern "C" Q_DECL_EXPORT
QTextDocumentFragment *ritual_get_22QQuickTextEditMimeData8fragment(
    QQuickTextEditMimeData *self) {
  return &self->fragment;
}

//  writes the data member QTextDocumentFragment
//      QQuickTextEditMimeData::fragment
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickTextEditMimeData8fragment(
    QQuickTextEditMimeData *self,
    const QTextDocumentFragment *value) {
  self->fragment = *value;
}
