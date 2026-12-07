//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qtextmarkdownimporter_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtGui/qtguiglobal.h>
#include <QtGui/private/qtguiglobal_p.h>
#if QT_CONFIG(textmarkdownreader)
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qtextmarkdownimporter_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>

//  QTextMarkdownImporter::QTextMarkdownImporter(QTextDocument *doc, Features
//      features)
extern "C" Q_DECL_EXPORT
QTextMarkdownImporter *ritual_ZN21QTextMarkdownImporterC1EP13QTextDocument6QFlagsINS_7FeatureEE(
    QTextDocument *doc,
    int features) {
  return new QTextMarkdownImporter(
      doc,
      QFlags<QTextMarkdownImporter::Feature>::fromInt(features));
}

//  QTextMarkdownImporter::QTextMarkdownImporter(QTextDocument *doc,
//      QTextDocument::MarkdownFeatures features)
extern "C" Q_DECL_EXPORT
QTextMarkdownImporter *ritual_ZN21QTextMarkdownImporterC1EP13QTextDocument6QFlagsINS0_15MarkdownFeatureEE(
    QTextDocument *doc,
    int features) {
  return new QTextMarkdownImporter(
      doc,
      QFlags<QTextDocument::MarkdownFeature>::fromInt(features));
}

//  void QTextMarkdownImporter::import(const QString &markdown)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QTextMarkdownImporter6importERK7QString(
    QTextMarkdownImporter *self,
    const QString *markdown) {
  self->import(*markdown);
}

//  int QTextMarkdownImporter::cbEnterBlock(int blockType, void *detail)
extern "C" Q_DECL_EXPORT
int ritual_ZN21QTextMarkdownImporter12cbEnterBlockEiPv(
    QTextMarkdownImporter *self,
    int blockType,
    void *detail) {
  return self->cbEnterBlock(blockType, detail);
}

//  int QTextMarkdownImporter::cbLeaveBlock(int blockType, void *detail)
extern "C" Q_DECL_EXPORT
int ritual_ZN21QTextMarkdownImporter12cbLeaveBlockEiPv(
    QTextMarkdownImporter *self,
    int blockType,
    void *detail) {
  return self->cbLeaveBlock(blockType, detail);
}

//  int QTextMarkdownImporter::cbEnterSpan(int spanType, void *detail)
extern "C" Q_DECL_EXPORT
int ritual_ZN21QTextMarkdownImporter11cbEnterSpanEiPv(
    QTextMarkdownImporter *self,
    int spanType,
    void *detail) {
  return self->cbEnterSpan(spanType, detail);
}

//  int QTextMarkdownImporter::cbLeaveSpan(int spanType, void *detail)
extern "C" Q_DECL_EXPORT
int ritual_ZN21QTextMarkdownImporter11cbLeaveSpanEiPv(
    QTextMarkdownImporter *self,
    int spanType,
    void *detail) {
  return self->cbLeaveSpan(spanType, detail);
}

//  int QTextMarkdownImporter::cbText(int textType, const char *text,
//      unsigned int size)
extern "C" Q_DECL_EXPORT
int ritual_ZN21QTextMarkdownImporter6cbTextEiPKcj(
    QTextMarkdownImporter *self,
    int textType,
    const char *text,
    unsigned int size) {
  return self->cbText(textType, text, size);
}

//  void QTextMarkdownImporter::insertBlock()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QTextMarkdownImporter11insertBlockEv(
    QTextMarkdownImporter *self) {
  self->insertBlock();
}

//  QTextMarkdownImporter::~QTextMarkdownImporter()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QTextMarkdownImporterD1Ev(QTextMarkdownImporter *self) {
  delete self;
}

#endif  // QT_CONFIG(textmarkdownreader)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(textmarkdownreader)
#include <QtGui/qtextcursor.h>
#include <QtGui/qfont.h>
#include <QtGui/qpalette.h>
#include <QtGui/qtextformat.h>
#include <QtCore/qlist.h>

//  QTextMarkdownImporter::QTextMarkdownImporter(const QTextMarkdownImporter
//      &other)
extern "C" Q_DECL_EXPORT
QTextMarkdownImporter *ritual_ZN21QTextMarkdownImporterC1ERKS_(
    const QTextMarkdownImporter *other) {
  return new QTextMarkdownImporter(*other);
}

//  reads the data member QTextCursor QTextMarkdownImporter::m_cursor
extern "C" Q_DECL_EXPORT
QTextCursor *ritual_get_21QTextMarkdownImporter8m_cursor(
    QTextMarkdownImporter *self) {
  return &self->m_cursor;
}

//  writes the data member QTextCursor QTextMarkdownImporter::m_cursor
extern "C" Q_DECL_EXPORT
void ritual_set_21QTextMarkdownImporter8m_cursor(
    QTextMarkdownImporter *self,
    const QTextCursor *value) {
  self->m_cursor = *value;
}

//  reads the data member QTextTable * QTextMarkdownImporter::m_currentTable
extern "C" Q_DECL_EXPORT
QTextTable *ritual_get_21QTextMarkdownImporter14m_currentTable(
    QTextMarkdownImporter *self) {
  return self->m_currentTable;
}

//  writes the data member QTextTable * QTextMarkdownImporter::m_currentTable
extern "C" Q_DECL_EXPORT
void ritual_set_21QTextMarkdownImporter14m_currentTable(
    QTextMarkdownImporter *self,
    QTextTable *value) {
  self->m_currentTable = value;
}

#if QT_CONFIG(regularexpression)
//  reads the data member QString QTextMarkdownImporter::m_htmlAccumulator
extern "C" Q_DECL_EXPORT
QString *ritual_get_21QTextMarkdownImporter17m_htmlAccumulator(
    QTextMarkdownImporter *self) {
  return new QString(self->m_htmlAccumulator);
}
#endif  // QT_CONFIG(regularexpression)

#if QT_CONFIG(regularexpression)
//  writes the data member QString QTextMarkdownImporter::m_htmlAccumulator
extern "C" Q_DECL_EXPORT
void ritual_set_21QTextMarkdownImporter17m_htmlAccumulator(
    QTextMarkdownImporter *self,
    const QString *value) {
  self->m_htmlAccumulator = *value;
}
#endif  // QT_CONFIG(regularexpression)

//  reads the data member QString QTextMarkdownImporter::m_blockCodeLanguage
extern "C" Q_DECL_EXPORT
QString *ritual_get_21QTextMarkdownImporter19m_blockCodeLanguage(
    QTextMarkdownImporter *self) {
  return new QString(self->m_blockCodeLanguage);
}

//  writes the data member QString QTextMarkdownImporter::m_blockCodeLanguage
extern "C" Q_DECL_EXPORT
void ritual_set_21QTextMarkdownImporter19m_blockCodeLanguage(
    QTextMarkdownImporter *self,
    const QString *value) {
  self->m_blockCodeLanguage = *value;
}

//  reads the data member QList<int>
//      QTextMarkdownImporter::m_nonEmptyTableCells
extern "C" Q_DECL_EXPORT
QList<int> *ritual_get_21QTextMarkdownImporter20m_nonEmptyTableCells(
    QTextMarkdownImporter *self) {
  return &self->m_nonEmptyTableCells;
}

//  writes the data member QList<int>
//      QTextMarkdownImporter::m_nonEmptyTableCells
extern "C" Q_DECL_EXPORT
void ritual_set_21QTextMarkdownImporter20m_nonEmptyTableCells(
    QTextMarkdownImporter *self,
    const QList<int> *value) {
  self->m_nonEmptyTableCells = *value;
}

//  reads the data member QFont QTextMarkdownImporter::m_monoFont
extern "C" Q_DECL_EXPORT
QFont *ritual_get_21QTextMarkdownImporter10m_monoFont(
    QTextMarkdownImporter *self) {
  return &self->m_monoFont;
}

//  writes the data member QFont QTextMarkdownImporter::m_monoFont
extern "C" Q_DECL_EXPORT
void ritual_set_21QTextMarkdownImporter10m_monoFont(
    QTextMarkdownImporter *self,
    const QFont *value) {
  self->m_monoFont = *value;
}

//  reads the data member QPalette QTextMarkdownImporter::m_palette
extern "C" Q_DECL_EXPORT
QPalette *ritual_get_21QTextMarkdownImporter9m_palette(
    QTextMarkdownImporter *self) {
  return &self->m_palette;
}

//  writes the data member QPalette QTextMarkdownImporter::m_palette
extern "C" Q_DECL_EXPORT
void ritual_set_21QTextMarkdownImporter9m_palette(
    QTextMarkdownImporter *self,
    const QPalette *value) {
  self->m_palette = *value;
}

#if QT_CONFIG(regularexpression)
//  reads the data member int QTextMarkdownImporter::m_htmlTagDepth
extern "C" Q_DECL_EXPORT
int ritual_get_21QTextMarkdownImporter14m_htmlTagDepth(
    QTextMarkdownImporter *self) {
  return self->m_htmlTagDepth;
}
#endif  // QT_CONFIG(regularexpression)

#if QT_CONFIG(regularexpression)
//  writes the data member int QTextMarkdownImporter::m_htmlTagDepth
extern "C" Q_DECL_EXPORT
void ritual_set_21QTextMarkdownImporter14m_htmlTagDepth(
    QTextMarkdownImporter *self,
    int value) {
  self->m_htmlTagDepth = value;
}
#endif  // QT_CONFIG(regularexpression)

//  reads the data member int QTextMarkdownImporter::m_blockQuoteDepth
extern "C" Q_DECL_EXPORT
int ritual_get_21QTextMarkdownImporter17m_blockQuoteDepth(
    QTextMarkdownImporter *self) {
  return self->m_blockQuoteDepth;
}

//  writes the data member int QTextMarkdownImporter::m_blockQuoteDepth
extern "C" Q_DECL_EXPORT
void ritual_set_21QTextMarkdownImporter17m_blockQuoteDepth(
    QTextMarkdownImporter *self,
    int value) {
  self->m_blockQuoteDepth = value;
}

//  reads the data member int QTextMarkdownImporter::m_tableColumnCount
extern "C" Q_DECL_EXPORT
int ritual_get_21QTextMarkdownImporter18m_tableColumnCount(
    QTextMarkdownImporter *self) {
  return self->m_tableColumnCount;
}

//  writes the data member int QTextMarkdownImporter::m_tableColumnCount
extern "C" Q_DECL_EXPORT
void ritual_set_21QTextMarkdownImporter18m_tableColumnCount(
    QTextMarkdownImporter *self,
    int value) {
  self->m_tableColumnCount = value;
}

//  reads the data member int QTextMarkdownImporter::m_tableRowCount
extern "C" Q_DECL_EXPORT
int ritual_get_21QTextMarkdownImporter15m_tableRowCount(
    QTextMarkdownImporter *self) {
  return self->m_tableRowCount;
}

//  writes the data member int QTextMarkdownImporter::m_tableRowCount
extern "C" Q_DECL_EXPORT
void ritual_set_21QTextMarkdownImporter15m_tableRowCount(
    QTextMarkdownImporter *self,
    int value) {
  self->m_tableRowCount = value;
}

//  reads the data member int QTextMarkdownImporter::m_tableCol
extern "C" Q_DECL_EXPORT
int ritual_get_21QTextMarkdownImporter10m_tableCol(
    QTextMarkdownImporter *self) {
  return self->m_tableCol;
}

//  writes the data member int QTextMarkdownImporter::m_tableCol
extern "C" Q_DECL_EXPORT
void ritual_set_21QTextMarkdownImporter10m_tableCol(
    QTextMarkdownImporter *self,
    int value) {
  self->m_tableCol = value;
}

//  reads the data member int QTextMarkdownImporter::m_paragraphMargin
extern "C" Q_DECL_EXPORT
int ritual_get_21QTextMarkdownImporter17m_paragraphMargin(
    QTextMarkdownImporter *self) {
  return self->m_paragraphMargin;
}

//  writes the data member int QTextMarkdownImporter::m_paragraphMargin
extern "C" Q_DECL_EXPORT
void ritual_set_21QTextMarkdownImporter17m_paragraphMargin(
    QTextMarkdownImporter *self,
    int value) {
  self->m_paragraphMargin = value;
}

//  reads the data member int QTextMarkdownImporter::m_blockType
extern "C" Q_DECL_EXPORT
int ritual_get_21QTextMarkdownImporter11m_blockType(
    QTextMarkdownImporter *self) {
  return self->m_blockType;
}

//  writes the data member int QTextMarkdownImporter::m_blockType
extern "C" Q_DECL_EXPORT
void ritual_set_21QTextMarkdownImporter11m_blockType(
    QTextMarkdownImporter *self,
    int value) {
  self->m_blockType = value;
}

//  reads the data member char QTextMarkdownImporter::m_blockCodeFence
extern "C" Q_DECL_EXPORT
char ritual_get_21QTextMarkdownImporter16m_blockCodeFence(
    QTextMarkdownImporter *self) {
  return self->m_blockCodeFence;
}

//  writes the data member char QTextMarkdownImporter::m_blockCodeFence
extern "C" Q_DECL_EXPORT
void ritual_set_21QTextMarkdownImporter16m_blockCodeFence(
    QTextMarkdownImporter *self,
    char value) {
  self->m_blockCodeFence = value;
}

//  reads the data member Features QTextMarkdownImporter::m_features
extern "C" Q_DECL_EXPORT
int ritual_get_21QTextMarkdownImporter10m_features(
    QTextMarkdownImporter *self) {
  return static_cast<int>(self->m_features.toInt());
}

//  writes the data member Features QTextMarkdownImporter::m_features
extern "C" Q_DECL_EXPORT
void ritual_set_21QTextMarkdownImporter10m_features(
    QTextMarkdownImporter *self,
    int value) {
  self->m_features = QFlags<QTextMarkdownImporter::Feature>::fromInt(value);
}

//  reads the data member QTextImageFormat
//      QTextMarkdownImporter::m_imageFormat
extern "C" Q_DECL_EXPORT
QTextImageFormat *ritual_get_21QTextMarkdownImporter13m_imageFormat(
    QTextMarkdownImporter *self) {
  return &self->m_imageFormat;
}

//  writes the data member QTextImageFormat
//      QTextMarkdownImporter::m_imageFormat
extern "C" Q_DECL_EXPORT
void ritual_set_21QTextMarkdownImporter13m_imageFormat(
    QTextMarkdownImporter *self,
    const QTextImageFormat *value) {
  self->m_imageFormat = *value;
}

//  reads the data member QTextListFormat QTextMarkdownImporter::m_listFormat
extern "C" Q_DECL_EXPORT
QTextListFormat *ritual_get_21QTextMarkdownImporter12m_listFormat(
    QTextMarkdownImporter *self) {
  return &self->m_listFormat;
}

//  writes the data member QTextListFormat
//      QTextMarkdownImporter::m_listFormat
extern "C" Q_DECL_EXPORT
void ritual_set_21QTextMarkdownImporter12m_listFormat(
    QTextMarkdownImporter *self,
    const QTextListFormat *value) {
  self->m_listFormat = *value;
}

//  reads the data member QTextBlockFormat::MarkerType
//      QTextMarkdownImporter::m_markerType
extern "C" Q_DECL_EXPORT
QTextBlockFormat::MarkerType ritual_get_21QTextMarkdownImporter12m_markerType(
    QTextMarkdownImporter *self) {
  return self->m_markerType;
}

//  writes the data member QTextBlockFormat::MarkerType
//      QTextMarkdownImporter::m_markerType
extern "C" Q_DECL_EXPORT
void ritual_set_21QTextMarkdownImporter12m_markerType(
    QTextMarkdownImporter *self,
    QTextBlockFormat::MarkerType value) {
  self->m_markerType = value;
}

//  reads the data member bool QTextMarkdownImporter::m_needsInsertBlock
extern "C" Q_DECL_EXPORT
bool ritual_get_21QTextMarkdownImporter18m_needsInsertBlock(
    QTextMarkdownImporter *self) {
  return self->m_needsInsertBlock;
}

//  writes the data member bool QTextMarkdownImporter::m_needsInsertBlock
extern "C" Q_DECL_EXPORT
void ritual_set_21QTextMarkdownImporter18m_needsInsertBlock(
    QTextMarkdownImporter *self,
    bool value) {
  self->m_needsInsertBlock = value;
}

//  reads the data member bool QTextMarkdownImporter::m_needsInsertList
extern "C" Q_DECL_EXPORT
bool ritual_get_21QTextMarkdownImporter17m_needsInsertList(
    QTextMarkdownImporter *self) {
  return self->m_needsInsertList;
}

//  writes the data member bool QTextMarkdownImporter::m_needsInsertList
extern "C" Q_DECL_EXPORT
void ritual_set_21QTextMarkdownImporter17m_needsInsertList(
    QTextMarkdownImporter *self,
    bool value) {
  self->m_needsInsertList = value;
}

//  reads the data member bool QTextMarkdownImporter::m_listItem
extern "C" Q_DECL_EXPORT
bool ritual_get_21QTextMarkdownImporter10m_listItem(
    QTextMarkdownImporter *self) {
  return self->m_listItem;
}

//  writes the data member bool QTextMarkdownImporter::m_listItem
extern "C" Q_DECL_EXPORT
void ritual_set_21QTextMarkdownImporter10m_listItem(
    QTextMarkdownImporter *self,
    bool value) {
  self->m_listItem = value;
}

//  reads the data member bool QTextMarkdownImporter::m_codeBlock
extern "C" Q_DECL_EXPORT
bool ritual_get_21QTextMarkdownImporter11m_codeBlock(
    QTextMarkdownImporter *self) {
  return self->m_codeBlock;
}

//  writes the data member bool QTextMarkdownImporter::m_codeBlock
extern "C" Q_DECL_EXPORT
void ritual_set_21QTextMarkdownImporter11m_codeBlock(
    QTextMarkdownImporter *self,
    bool value) {
  self->m_codeBlock = value;
}

//  reads the data member bool QTextMarkdownImporter::m_imageSpan
extern "C" Q_DECL_EXPORT
bool ritual_get_21QTextMarkdownImporter11m_imageSpan(
    QTextMarkdownImporter *self) {
  return self->m_imageSpan;
}

//  writes the data member bool QTextMarkdownImporter::m_imageSpan
extern "C" Q_DECL_EXPORT
void ritual_set_21QTextMarkdownImporter11m_imageSpan(
    QTextMarkdownImporter *self,
    bool value) {
  self->m_imageSpan = value;
}

#endif  // QT_CONFIG(textmarkdownreader)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(textmarkdownreader)

//  the QMetaType of QTextMarkdownImporter, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QTextMarkdownImporter() {
  return new QMetaType(QMetaType::fromType<QTextMarkdownImporter>());
}

#endif  // QT_CONFIG(textmarkdownreader)
