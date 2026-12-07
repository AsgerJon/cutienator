//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qquicktextdocument_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#include <QtQuick/qquicktextdocument.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qquicktextdocument_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qurl.h>
#include <QtCore/qstring.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/qquicktextdocument.h>
#include <QtQuick/private/qquicktextdocument_p.h>
#include <QtQuick/private/qquicktextedit_p.h>
#include <QtQml/qqmlcontext.h>
#include <QtQml/qqmlfile.h>
#include <QtQml/qqmlinfo.h>
#include <QtQuick/private/qquickpixmap_p.h>
#include <QtCore/qfile.h>
#include <QtCore/qpointer.h>
#include <cstring>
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

//  from ../qtdeclarative/src/quick/items/qquicktextdocument.cpp, line 375, as _ZN25QQuickTextDocumentPrivate7writeToERK4QUrl
inline void QQuickTextDocumentPrivate::writeTo(const QUrl &fileUrl)
{
    auto *doc = editor->document();
    if (!doc)
        return;

    const QString filePath = QQmlFile::urlToLocalFileOrQrc(fileUrl);
    const bool sameUrl = fileUrl == url;
    if (!sameUrl) {
#if QT_CONFIG(mimetype)
        const auto type = QMimeDatabase().mimeTypeForUrl(fileUrl);
        if (type.inherits("text/html"_L1))
            detectedFormat = Qt::RichText;
        else if (type.inherits("text/markdown"_L1))
            detectedFormat = Qt::MarkdownText;
        else
            detectedFormat = Qt::PlainText;
#else
        if (filePath.endsWith(".html"_L1, Qt::CaseInsensitive) ||
            filePath.endsWith(".htm"_L1, Qt::CaseInsensitive))
            detectedFormat = Qt::RichText;
        else if (filePath.endsWith(".md"_L1, Qt::CaseInsensitive) ||
                 filePath.endsWith(".markdown"_L1, Qt::CaseInsensitive))
            detectedFormat = Qt::MarkdownText;
        else
            detectedFormat = Qt::PlainText;
#endif
    }
    QFile file(filePath);
    if (!file.open(QFile::WriteOnly | QFile::Truncate |
                   (detectedFormat == Qt::RichText ? QFile::NotOpen : QFile::Text))) {
        setStatus(QQuickTextDocument::Status::WriteError,
                  QQuickTextDocument::tr("Cannot save: %1").arg(file.errorString()));
        return;
    }
    setStatus(QQuickTextDocument::Status::Saving, {});
    QByteArray raw;

    switch (detectedFormat) {
#if QT_CONFIG(textmarkdownwriter)
    case Qt::MarkdownText:
        raw = doc->toMarkdown().toUtf8();
        break;
#endif
#if QT_CONFIG(texthtmlparser)
    case Qt::RichText:
        if (sameUrl && encoding) {
            QStringEncoder enc(*encoding);
            raw = enc.encode(doc->toHtml());
        } else {
            // default to UTF-8 unless the user is saving the same file as previously loaded
            raw = doc->toHtml().toUtf8();
        }
        break;
#endif
    default:
        raw = doc->toPlainText().toUtf8();
        break;
    }

    file.write(raw);
    file.close();
    setStatus(QQuickTextDocument::Status::Saved, {});
    doc->setModified(false);
}

//  from ../qtdeclarative/src/quick/items/qquicktextdocument.cpp, line 441, as _ZNK25QQuickTextDocumentPrivate8documentEv
inline QTextDocument *QQuickTextDocumentPrivate::document() const
{
    return editor->document();
}

//  from ../qtdeclarative/src/quick/items/qquicktextdocument.cpp, line 446, as _ZN25QQuickTextDocumentPrivate11setDocumentEP13QTextDocument
inline void QQuickTextDocumentPrivate::setDocument(QTextDocument *doc)
{
    Q_Q(QQuickTextDocument);
    QTextDocument *oldDoc = editor->document();
    if (doc == oldDoc)
        return;

    if (oldDoc)
        oldDoc->disconnect(q);
    if (doc) {
        q->connect(doc, &QTextDocument::modificationChanged,
                   q, &QQuickTextDocument::modifiedChanged);
    }
    editor->setDocument(doc);
    emit q->textDocumentChanged();
}

//  from ../qtdeclarative/src/quick/items/qquicktextdocument.cpp, line 176, as _ZN25QQuickTextDocumentPrivate9setStatusEN18QQuickTextDocument6StatusERK7QString
inline void QQuickTextDocumentPrivate::setStatus(QQuickTextDocument::Status s, const QString &err)
{
    Q_Q(QQuickTextDocument);
    if (status == s)
        return;

    status = s;
    emit q->statusChanged();

    if (errorString == err)
        return;
    errorString = err;
    emit q->errorStringChanged();
    if (!err.isEmpty())
        qmlWarning(q) << err;
}
//  -----------------------------------------------------------------------

//  A QQuickTextDocumentPrivate that Python can take functions over in. Every QQuickTextDocumentPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQQuickTextDocumentPrivateCall0)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQQuickTextDocumentPrivate : public QQuickTextDocumentPrivate {
public:
  using QQuickTextDocumentPrivate::QQuickTextDocumentPrivate;
  void *taken[1] = {};

  bool take(const char *key, void *call) {
#if !defined(QT_NO_DEBUG_STREAM)
    if (!std::strcmp(key, "_ZNK14QObjectPrivate18writeToDebugStreamER6QDebug")) {
      taken[0] = call;
      return true;
    }
#endif  // !defined(QT_NO_DEBUG_STREAM)
    return false;
  }

#if !defined(QT_NO_DEBUG_STREAM)
  //  void QObjectPrivate::writeToDebugStream(QDebug &a0) const
  void writeToDebugStream(QDebug &a0) const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQQuickTextDocumentPrivateCall0 cuteCall = reinterpret_cast<CuteQQuickTextDocumentPrivateCall0>(taken[0]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QQuickTextDocument *QQuickTextDocumentPrivate::q_func()
extern "C" Q_DECL_EXPORT
QQuickTextDocument *ritual_ZN25QQuickTextDocumentPrivate6q_funcEv(
    QQuickTextDocumentPrivate *self) {
  return self->q_func();
}

//  const QQuickTextDocument *QQuickTextDocumentPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QQuickTextDocument *ritual_ZNK25QQuickTextDocumentPrivate6q_funcEv(
    const QQuickTextDocumentPrivate *self) {
  return self->q_func();
}

//  QQuickTextDocumentPrivate
//      *QQuickTextDocumentPrivate::get(QQuickTextDocument *doc)
extern "C" Q_DECL_EXPORT
QQuickTextDocumentPrivate *ritual_ZN25QQuickTextDocumentPrivate3getEP18QQuickTextDocument(
    QQuickTextDocument *doc) {
  return QQuickTextDocumentPrivate::get(doc);
}

//  const QQuickTextDocumentPrivate *QQuickTextDocumentPrivate::get(const
//      QQuickTextDocument *doc)
extern "C" Q_DECL_EXPORT
const QQuickTextDocumentPrivate *ritual_ZN25QQuickTextDocumentPrivate3getEPK18QQuickTextDocument(
    const QQuickTextDocument *doc) {
  return QQuickTextDocumentPrivate::get(doc);
}

//  void QQuickTextDocumentPrivate::writeTo(const QUrl &fileUrl)
extern "C" Q_DECL_EXPORT
void ritual_ZN25QQuickTextDocumentPrivate7writeToERK4QUrl(
    QQuickTextDocumentPrivate *self,
    const QUrl *fileUrl) {
  self->writeTo(*fileUrl);
}

//  QTextDocument *QQuickTextDocumentPrivate::document() const
extern "C" Q_DECL_EXPORT
QTextDocument *ritual_ZNK25QQuickTextDocumentPrivate8documentEv(
    const QQuickTextDocumentPrivate *self) {
  return self->document();
}

//  void QQuickTextDocumentPrivate::setDocument(QTextDocument *doc)
extern "C" Q_DECL_EXPORT
void ritual_ZN25QQuickTextDocumentPrivate11setDocumentEP13QTextDocument(
    QQuickTextDocumentPrivate *self,
    QTextDocument *doc) {
  self->setDocument(doc);
}

//  void QQuickTextDocumentPrivate::setStatus(QQuickTextDocument::Status s,
//      const QString &err)
extern "C" Q_DECL_EXPORT
void ritual_ZN25QQuickTextDocumentPrivate9setStatusEN18QQuickTextDocument6StatusERK7QString(
    QQuickTextDocumentPrivate *self,
    QQuickTextDocument::Status s,
    const QString *err) {
  self->setStatus(s, *err);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQuickTextDocumentPrivate::QQuickTextDocumentPrivate()
extern "C" Q_DECL_EXPORT
QQuickTextDocumentPrivate *ritual_ZN25QQuickTextDocumentPrivateC1Ev() {
  return new CuteQQuickTextDocumentPrivate();
}

//  reads the data member QQuickTextEdit * QQuickTextDocumentPrivate::editor
extern "C" Q_DECL_EXPORT
QQuickTextEdit *ritual_get_25QQuickTextDocumentPrivate6editor(
    QQuickTextDocumentPrivate *self) {
  return self->editor;
}

//  writes the data member QQuickTextEdit * QQuickTextDocumentPrivate::editor
extern "C" Q_DECL_EXPORT
void ritual_set_25QQuickTextDocumentPrivate6editor(
    QQuickTextDocumentPrivate *self,
    QQuickTextEdit *value) {
  self->editor = value;
}

//  reads the data member QUrl QQuickTextDocumentPrivate::url
extern "C" Q_DECL_EXPORT
QUrl *ritual_get_25QQuickTextDocumentPrivate3url(
    QQuickTextDocumentPrivate *self) {
  return &self->url;
}

//  writes the data member QUrl QQuickTextDocumentPrivate::url
extern "C" Q_DECL_EXPORT
void ritual_set_25QQuickTextDocumentPrivate3url(
    QQuickTextDocumentPrivate *self,
    const QUrl *value) {
  self->url = *value;
}

//  reads the data member QString QQuickTextDocumentPrivate::errorString
extern "C" Q_DECL_EXPORT
QString *ritual_get_25QQuickTextDocumentPrivate11errorString(
    QQuickTextDocumentPrivate *self) {
  return new QString(self->errorString);
}

//  writes the data member QString QQuickTextDocumentPrivate::errorString
extern "C" Q_DECL_EXPORT
void ritual_set_25QQuickTextDocumentPrivate11errorString(
    QQuickTextDocumentPrivate *self,
    const QString *value) {
  self->errorString = *value;
}

//  reads the data member Qt::TextFormat
//      QQuickTextDocumentPrivate::detectedFormat
extern "C" Q_DECL_EXPORT
Qt::TextFormat ritual_get_25QQuickTextDocumentPrivate14detectedFormat(
    QQuickTextDocumentPrivate *self) {
  return self->detectedFormat;
}

//  writes the data member Qt::TextFormat
//      QQuickTextDocumentPrivate::detectedFormat
extern "C" Q_DECL_EXPORT
void ritual_set_25QQuickTextDocumentPrivate14detectedFormat(
    QQuickTextDocumentPrivate *self,
    Qt::TextFormat value) {
  self->detectedFormat = value;
}

//  reads the data member QQuickTextDocument::Status
//      QQuickTextDocumentPrivate::status
extern "C" Q_DECL_EXPORT
QQuickTextDocument::Status ritual_get_25QQuickTextDocumentPrivate6status(
    QQuickTextDocumentPrivate *self) {
  return self->status;
}

//  writes the data member QQuickTextDocument::Status
//      QQuickTextDocumentPrivate::status
extern "C" Q_DECL_EXPORT
void ritual_set_25QQuickTextDocumentPrivate6status(
    QQuickTextDocumentPrivate *self,
    QQuickTextDocument::Status value) {
  self->status = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  reads the data member std::optional<QStringConverter::Encoding>
//      QQuickTextDocumentPrivate::encoding
extern "C" Q_DECL_EXPORT
long long *ritual_get_25QQuickTextDocumentPrivate8encoding(
    QQuickTextDocumentPrivate *self) {
  static thread_local long long held;
  return [](const std::optional<QStringConverter::Encoding> &given) -> long long * {
    if (!given) return nullptr;
    held = static_cast<long long>(*given);
    return &held;
  }(self->encoding);
}

//  writes the data member std::optional<QStringConverter::Encoding>
//      QQuickTextDocumentPrivate::encoding
extern "C" Q_DECL_EXPORT
void ritual_set_25QQuickTextDocumentPrivate8encoding(
    QQuickTextDocumentPrivate *self,
    const long long *value) {
  self->encoding = value ? std::optional<QStringConverter::Encoding>(static_cast<QStringConverter::Encoding>(*value)) : std::optional<QStringConverter::Encoding>();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  a Python function taken by a CuteQQuickTextDocumentPrivate, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQuickTextDocumentPrivate(
    QQuickTextDocumentPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQuickTextDocumentPrivate *>(self)->take(key, call);
}

//  the QMetaType of QQuickTextDocumentPrivate, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickTextDocumentPrivate() {
  return new QMetaType(QMetaType::fromType<QQuickTextDocumentPrivate>());
}
