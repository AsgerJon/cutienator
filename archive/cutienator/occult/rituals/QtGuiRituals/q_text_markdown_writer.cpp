//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qtextmarkdownwriter_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtCore/qglobal.h>
#include <QtGui/qtguiglobal.h>
#include <QtGui/private/qtguiglobal_p.h>
#if QT_CONFIG(textmarkdownwriter)
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qtextmarkdownwriter_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qtextobject.h>
#include <QtCore/qstring.h>

//  QTextMarkdownWriter::QTextMarkdownWriter(QTextStream &stream,
//      QTextDocument::MarkdownFeatures features)
extern "C" Q_DECL_EXPORT
QTextMarkdownWriter *ritual_ZN19QTextMarkdownWriterC1ER11QTextStream6QFlagsIN13QTextDocument15MarkdownFeatureEE(
    QTextStream *stream,
    int features) {
  return new QTextMarkdownWriter(
      *stream,
      QFlags<QTextDocument::MarkdownFeature>::fromInt(features));
}

//  bool QTextMarkdownWriter::writeAll(const QTextDocument *document)
extern "C" Q_DECL_EXPORT
bool ritual_ZN19QTextMarkdownWriter8writeAllEPK13QTextDocument(
    QTextMarkdownWriter *self,
    const QTextDocument *document) {
  return self->writeAll(document);
}

#if QT_CONFIG(itemmodel)
//  void QTextMarkdownWriter::writeTable(const QAbstractItemModel *table)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QTextMarkdownWriter10writeTableEPK18QAbstractItemModel(
    QTextMarkdownWriter *self,
    const QAbstractItemModel *table) {
  self->writeTable(table);
}
#endif  // QT_CONFIG(itemmodel)

//  int QTextMarkdownWriter::writeBlock(const QTextBlock &block, bool table,
//      bool ignoreFormat, bool ignoreEmpty)
extern "C" Q_DECL_EXPORT
int ritual_ZN19QTextMarkdownWriter10writeBlockERK10QTextBlockbbb(
    QTextMarkdownWriter *self,
    const QTextBlock *block,
    bool table,
    bool ignoreFormat,
    bool ignoreEmpty) {
  return self->writeBlock(*block, table, ignoreFormat, ignoreEmpty);
}

//  void QTextMarkdownWriter::writeFrame(const QTextFrame *frame)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QTextMarkdownWriter10writeFrameEPK10QTextFrame(
    QTextMarkdownWriter *self,
    const QTextFrame *frame) {
  self->writeFrame(frame);
}

//  void QTextMarkdownWriter::writeFrontMatter(const QString &fm)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QTextMarkdownWriter16writeFrontMatterERK7QString(
    QTextMarkdownWriter *self,
    const QString *fm) {
  self->writeFrontMatter(*fm);
}

//  ListInfo QTextMarkdownWriter::listInfo(QTextList *list)
extern "C" Q_DECL_EXPORT
QTextMarkdownWriter::ListInfo *ritual_ZN19QTextMarkdownWriter8listInfoEP9QTextList(
    QTextMarkdownWriter *self,
    QTextList *list) {
  return new QTextMarkdownWriter::ListInfo(self->listInfo(list));
}

//  void QTextMarkdownWriter::setLinePrefixForBlockQuote(int level)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QTextMarkdownWriter26setLinePrefixForBlockQuoteEi(
    QTextMarkdownWriter *self,
    int level) {
  self->setLinePrefixForBlockQuote(level);
}

//  QTextMarkdownWriter::~QTextMarkdownWriter()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QTextMarkdownWriterD1Ev(QTextMarkdownWriter *self) {
  delete self;
}

//  a QTextMarkdownWriter::ListInfo a ritual of QTextMarkdownWriter gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QTextMarkdownWriter__QTextMarkdownWriter_ListInfo(
    QTextMarkdownWriter::ListInfo *self) {
  delete self;
}

#endif  // QT_CONFIG(textmarkdownwriter)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(textmarkdownwriter)

//  QTextMarkdownWriter::QTextMarkdownWriter(const QTextMarkdownWriter
//      &other)
extern "C" Q_DECL_EXPORT
QTextMarkdownWriter *ritual_ZN19QTextMarkdownWriterC1ERKS_(
    const QTextMarkdownWriter *other) {
  return new QTextMarkdownWriter(*other);
}

//  reads the data member QTextStream & QTextMarkdownWriter::m_stream
extern "C" Q_DECL_EXPORT
QTextStream *ritual_get_19QTextMarkdownWriter8m_stream(
    QTextMarkdownWriter *self) {
  return &(self->m_stream);
}

//  reads the data member QTextDocument::MarkdownFeatures
//      QTextMarkdownWriter::m_features
extern "C" Q_DECL_EXPORT
int ritual_get_19QTextMarkdownWriter10m_features(QTextMarkdownWriter *self) {
  return static_cast<int>(self->m_features.toInt());
}

//  writes the data member QTextDocument::MarkdownFeatures
//      QTextMarkdownWriter::m_features
extern "C" Q_DECL_EXPORT
void ritual_set_19QTextMarkdownWriter10m_features(
    QTextMarkdownWriter *self,
    int value) {
  self->m_features = QFlags<QTextDocument::MarkdownFeature>::fromInt(value);
}

//  reads the data member QString QTextMarkdownWriter::m_linePrefix
extern "C" Q_DECL_EXPORT
QString *ritual_get_19QTextMarkdownWriter12m_linePrefix(
    QTextMarkdownWriter *self) {
  return new QString(self->m_linePrefix);
}

//  writes the data member QString QTextMarkdownWriter::m_linePrefix
extern "C" Q_DECL_EXPORT
void ritual_set_19QTextMarkdownWriter12m_linePrefix(
    QTextMarkdownWriter *self,
    const QString *value) {
  self->m_linePrefix = *value;
}

//  reads the data member QString QTextMarkdownWriter::m_codeBlockFence
extern "C" Q_DECL_EXPORT
QString *ritual_get_19QTextMarkdownWriter16m_codeBlockFence(
    QTextMarkdownWriter *self) {
  return new QString(self->m_codeBlockFence);
}

//  writes the data member QString QTextMarkdownWriter::m_codeBlockFence
extern "C" Q_DECL_EXPORT
void ritual_set_19QTextMarkdownWriter16m_codeBlockFence(
    QTextMarkdownWriter *self,
    const QString *value) {
  self->m_codeBlockFence = *value;
}

//  reads the data member int QTextMarkdownWriter::m_wrappedLineIndent
extern "C" Q_DECL_EXPORT
int ritual_get_19QTextMarkdownWriter19m_wrappedLineIndent(
    QTextMarkdownWriter *self) {
  return self->m_wrappedLineIndent;
}

//  writes the data member int QTextMarkdownWriter::m_wrappedLineIndent
extern "C" Q_DECL_EXPORT
void ritual_set_19QTextMarkdownWriter19m_wrappedLineIndent(
    QTextMarkdownWriter *self,
    int value) {
  self->m_wrappedLineIndent = value;
}

//  reads the data member int QTextMarkdownWriter::m_lastListIndent
extern "C" Q_DECL_EXPORT
int ritual_get_19QTextMarkdownWriter16m_lastListIndent(
    QTextMarkdownWriter *self) {
  return self->m_lastListIndent;
}

//  writes the data member int QTextMarkdownWriter::m_lastListIndent
extern "C" Q_DECL_EXPORT
void ritual_set_19QTextMarkdownWriter16m_lastListIndent(
    QTextMarkdownWriter *self,
    int value) {
  self->m_lastListIndent = value;
}

//  reads the data member bool QTextMarkdownWriter::m_doubleNewlineWritten
extern "C" Q_DECL_EXPORT
bool ritual_get_19QTextMarkdownWriter22m_doubleNewlineWritten(
    QTextMarkdownWriter *self) {
  return self->m_doubleNewlineWritten;
}

//  writes the data member bool QTextMarkdownWriter::m_doubleNewlineWritten
extern "C" Q_DECL_EXPORT
void ritual_set_19QTextMarkdownWriter22m_doubleNewlineWritten(
    QTextMarkdownWriter *self,
    bool value) {
  self->m_doubleNewlineWritten = value;
}

//  reads the data member bool QTextMarkdownWriter::m_linePrefixWritten
extern "C" Q_DECL_EXPORT
bool ritual_get_19QTextMarkdownWriter19m_linePrefixWritten(
    QTextMarkdownWriter *self) {
  return self->m_linePrefixWritten;
}

//  writes the data member bool QTextMarkdownWriter::m_linePrefixWritten
extern "C" Q_DECL_EXPORT
void ritual_set_19QTextMarkdownWriter19m_linePrefixWritten(
    QTextMarkdownWriter *self,
    bool value) {
  self->m_linePrefixWritten = value;
}

//  reads the data member bool QTextMarkdownWriter::m_indentedCodeBlock
extern "C" Q_DECL_EXPORT
bool ritual_get_19QTextMarkdownWriter19m_indentedCodeBlock(
    QTextMarkdownWriter *self) {
  return self->m_indentedCodeBlock;
}

//  writes the data member bool QTextMarkdownWriter::m_indentedCodeBlock
extern "C" Q_DECL_EXPORT
void ritual_set_19QTextMarkdownWriter19m_indentedCodeBlock(
    QTextMarkdownWriter *self,
    bool value) {
  self->m_indentedCodeBlock = value;
}

//  reads the data member bool QTextMarkdownWriter::m_fencedCodeBlock
extern "C" Q_DECL_EXPORT
bool ritual_get_19QTextMarkdownWriter17m_fencedCodeBlock(
    QTextMarkdownWriter *self) {
  return self->m_fencedCodeBlock;
}

//  writes the data member bool QTextMarkdownWriter::m_fencedCodeBlock
extern "C" Q_DECL_EXPORT
void ritual_set_19QTextMarkdownWriter17m_fencedCodeBlock(
    QTextMarkdownWriter *self,
    bool value) {
  self->m_fencedCodeBlock = value;
}

#endif  // QT_CONFIG(textmarkdownwriter)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(textmarkdownwriter)

//  the QMetaType of QTextMarkdownWriter, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QTextMarkdownWriter() {
  return new QMetaType(QMetaType::fromType<QTextMarkdownWriter>());
}

#endif  // QT_CONFIG(textmarkdownwriter)
