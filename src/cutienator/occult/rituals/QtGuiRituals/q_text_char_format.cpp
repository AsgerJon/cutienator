//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/qtextformat.h, Qt 6.12.0. Changes made here are lost, save the ten
//  rituals of each of QMap<QFont::Tag, quint32> and QMap<QFont::Tag, float>,
//  ritual_cute_map_make_, _put_, _size_, _key_, _value_, _has_, _get_,
//  _drop_, _meta_type_ and _meta_association_ of QMap_QFont__Tag_quint32 and
//  of QMap_QFont__Tag_float, written by hand on 2026-12-07 and kept by hand;
//  see bin/dev_tooling/by_hand.txt. Edited by hand on 2026-12-24 (the
//  ledger's P272): 'fontFamily'.
#include <QtGui/qtextformat.h>
#include <QtGui/qfont.h>
#include <QtCore/qstring.h>
#include <QtCore/qvariant.h>
#include <QtGui/qcolor.h>
#include <QtGui/qpen.h>
#include <QtCore/qlist.h>
#include <QtCore/QMap>
#include <QtGui/QFont>

//  QTextCharFormat::QTextCharFormat()
extern "C" Q_DECL_EXPORT
QTextCharFormat *ritual_ZN15QTextCharFormatC1Ev() {
  return new QTextCharFormat();
}

//  bool QTextCharFormat::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15QTextCharFormat7isValidEv(const QTextCharFormat *self) {
  return self->isValid();
}

//  void QTextCharFormat::setFont(const QFont &font,
//      FontPropertiesInheritanceBehavior behavior)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QTextCharFormat7setFontERK5QFontNS_33FontPropertiesInheritanceBehaviorE(
    QTextCharFormat *self,
    const QFont *font,
    QTextCharFormat::FontPropertiesInheritanceBehavior behavior) {
  self->setFont(*font, behavior);
}

//  QFont QTextCharFormat::font() const
extern "C" Q_DECL_EXPORT
QFont *ritual_ZNK15QTextCharFormat4fontEv(const QTextCharFormat *self) {
  return new QFont(self->font());
}

#if QT_DEPRECATED_SINCE(6, 1)
//  void QTextCharFormat::setFontFamily(const QString &family)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QTextCharFormat13setFontFamilyERK7QString(
    QTextCharFormat *self,
    const QString *family) {
  self->setFontFamily(*family);
}
#endif  // QT_DEPRECATED_SINCE(6, 1)

#if QT_DEPRECATED_SINCE(6, 1)
//  QString QTextCharFormat::fontFamily() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK15QTextCharFormat10fontFamilyEv(
    const QTextCharFormat *self) {
  //  By hand on 2026-12-24 (the ledger's P274): Qt reads the first of the
  //  families, of an empty list too.
  const QStringList families =
      self->property(QTextFormat::FontFamilies).toStringList();
  return new QString(families.value(0));
}
#endif  // QT_DEPRECATED_SINCE(6, 1)

//  void QTextCharFormat::setFontFamilies(const QStringList &families)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QTextCharFormat15setFontFamiliesERK5QListI7QStringE(
    QTextCharFormat *self,
    const QList<QString> *families) {
  self->setFontFamilies(*families);
}

#if QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
//  QVariant QTextCharFormat::fontFamilies() const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK15QTextCharFormat12fontFamiliesEv(
    const QTextCharFormat *self) {
  return new QVariant(self->fontFamilies());
}
#endif  // QT_VERSION < QT_VERSION_CHECK(7, 0, 0)

//  void QTextCharFormat::setFontStyleName(const QString &styleName)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QTextCharFormat16setFontStyleNameERK7QString(
    QTextCharFormat *self,
    const QString *styleName) {
  self->setFontStyleName(*styleName);
}

#if QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
//  QVariant QTextCharFormat::fontStyleName() const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK15QTextCharFormat13fontStyleNameEv(
    const QTextCharFormat *self) {
  return new QVariant(self->fontStyleName());
}
#endif  // QT_VERSION < QT_VERSION_CHECK(7, 0, 0)

//  void QTextCharFormat::setFontPointSize(qreal size)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QTextCharFormat16setFontPointSizeEd(
    QTextCharFormat *self,
    qreal size) {
  self->setFontPointSize(size);
}

//  qreal QTextCharFormat::fontPointSize() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK15QTextCharFormat13fontPointSizeEv(
    const QTextCharFormat *self) {
  return self->fontPointSize();
}

//  void QTextCharFormat::setFontWeight(int weight)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QTextCharFormat13setFontWeightEi(
    QTextCharFormat *self,
    int weight) {
  self->setFontWeight(weight);
}

//  int QTextCharFormat::fontWeight() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK15QTextCharFormat10fontWeightEv(const QTextCharFormat *self) {
  return self->fontWeight();
}

//  void QTextCharFormat::setFontItalic(bool italic)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QTextCharFormat13setFontItalicEb(
    QTextCharFormat *self,
    bool italic) {
  self->setFontItalic(italic);
}

//  bool QTextCharFormat::fontItalic() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15QTextCharFormat10fontItalicEv(const QTextCharFormat *self) {
  return self->fontItalic();
}

//  void QTextCharFormat::setFontCapitalization(QFont::Capitalization
//      capitalization)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QTextCharFormat21setFontCapitalizationEN5QFont14CapitalizationE(
    QTextCharFormat *self,
    QFont::Capitalization capitalization) {
  self->setFontCapitalization(capitalization);
}

//  QFont::Capitalization QTextCharFormat::fontCapitalization() const
extern "C" Q_DECL_EXPORT
QFont::Capitalization ritual_ZNK15QTextCharFormat18fontCapitalizationEv(
    const QTextCharFormat *self) {
  return self->fontCapitalization();
}

//  void QTextCharFormat::setFontLetterSpacingType(QFont::SpacingType
//      letterSpacingType)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QTextCharFormat24setFontLetterSpacingTypeEN5QFont11SpacingTypeE(
    QTextCharFormat *self,
    QFont::SpacingType letterSpacingType) {
  self->setFontLetterSpacingType(letterSpacingType);
}

//  QFont::SpacingType QTextCharFormat::fontLetterSpacingType() const
extern "C" Q_DECL_EXPORT
QFont::SpacingType ritual_ZNK15QTextCharFormat21fontLetterSpacingTypeEv(
    const QTextCharFormat *self) {
  return self->fontLetterSpacingType();
}

//  void QTextCharFormat::setFontLetterSpacing(qreal spacing)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QTextCharFormat20setFontLetterSpacingEd(
    QTextCharFormat *self,
    qreal spacing) {
  self->setFontLetterSpacing(spacing);
}

//  qreal QTextCharFormat::fontLetterSpacing() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK15QTextCharFormat17fontLetterSpacingEv(
    const QTextCharFormat *self) {
  return self->fontLetterSpacing();
}

//  void QTextCharFormat::setFontWordSpacing(qreal spacing)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QTextCharFormat18setFontWordSpacingEd(
    QTextCharFormat *self,
    qreal spacing) {
  self->setFontWordSpacing(spacing);
}

//  qreal QTextCharFormat::fontWordSpacing() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK15QTextCharFormat15fontWordSpacingEv(
    const QTextCharFormat *self) {
  return self->fontWordSpacing();
}

//  void QTextCharFormat::setFontUnderline(bool underline)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QTextCharFormat16setFontUnderlineEb(
    QTextCharFormat *self,
    bool underline) {
  self->setFontUnderline(underline);
}

//  bool QTextCharFormat::fontUnderline() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15QTextCharFormat13fontUnderlineEv(
    const QTextCharFormat *self) {
  return self->fontUnderline();
}

//  void QTextCharFormat::setFontOverline(bool overline)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QTextCharFormat15setFontOverlineEb(
    QTextCharFormat *self,
    bool overline) {
  self->setFontOverline(overline);
}

//  bool QTextCharFormat::fontOverline() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15QTextCharFormat12fontOverlineEv(
    const QTextCharFormat *self) {
  return self->fontOverline();
}

//  void QTextCharFormat::setFontStrikeOut(bool strikeOut)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QTextCharFormat16setFontStrikeOutEb(
    QTextCharFormat *self,
    bool strikeOut) {
  self->setFontStrikeOut(strikeOut);
}

//  bool QTextCharFormat::fontStrikeOut() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15QTextCharFormat13fontStrikeOutEv(
    const QTextCharFormat *self) {
  return self->fontStrikeOut();
}

//  void QTextCharFormat::setUnderlineColor(const QColor &color)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QTextCharFormat17setUnderlineColorERK6QColor(
    QTextCharFormat *self,
    const QColor *color) {
  self->setUnderlineColor(*color);
}

//  QColor QTextCharFormat::underlineColor() const
extern "C" Q_DECL_EXPORT
QColor *ritual_ZNK15QTextCharFormat14underlineColorEv(
    const QTextCharFormat *self) {
  return new QColor(self->underlineColor());
}

//  void QTextCharFormat::setFontFixedPitch(bool fixedPitch)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QTextCharFormat17setFontFixedPitchEb(
    QTextCharFormat *self,
    bool fixedPitch) {
  self->setFontFixedPitch(fixedPitch);
}

//  bool QTextCharFormat::fontFixedPitch() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15QTextCharFormat14fontFixedPitchEv(
    const QTextCharFormat *self) {
  return self->fontFixedPitch();
}

//  void QTextCharFormat::setFontStretch(int factor)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QTextCharFormat14setFontStretchEi(
    QTextCharFormat *self,
    int factor) {
  self->setFontStretch(factor);
}

//  int QTextCharFormat::fontStretch() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK15QTextCharFormat11fontStretchEv(const QTextCharFormat *self) {
  return self->fontStretch();
}

//  void QTextCharFormat::setFontStyleHint(QFont::StyleHint hint,
//      QFont::StyleStrategy strategy)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QTextCharFormat16setFontStyleHintEN5QFont9StyleHintENS0_13StyleStrategyE(
    QTextCharFormat *self,
    QFont::StyleHint hint,
    QFont::StyleStrategy strategy) {
  self->setFontStyleHint(hint, strategy);
}

//  void QTextCharFormat::setFontStyleStrategy(QFont::StyleStrategy strategy)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QTextCharFormat20setFontStyleStrategyEN5QFont13StyleStrategyE(
    QTextCharFormat *self,
    QFont::StyleStrategy strategy) {
  self->setFontStyleStrategy(strategy);
}

//  QFont::StyleHint QTextCharFormat::fontStyleHint() const
extern "C" Q_DECL_EXPORT
QFont::StyleHint ritual_ZNK15QTextCharFormat13fontStyleHintEv(
    const QTextCharFormat *self) {
  return self->fontStyleHint();
}

//  QFont::StyleStrategy QTextCharFormat::fontStyleStrategy() const
extern "C" Q_DECL_EXPORT
QFont::StyleStrategy ritual_ZNK15QTextCharFormat17fontStyleStrategyEv(
    const QTextCharFormat *self) {
  return self->fontStyleStrategy();
}

//  void QTextCharFormat::setFontHintingPreference(QFont::HintingPreference
//      hintingPreference)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QTextCharFormat24setFontHintingPreferenceEN5QFont17HintingPreferenceE(
    QTextCharFormat *self,
    QFont::HintingPreference hintingPreference) {
  self->setFontHintingPreference(hintingPreference);
}

//  QFont::HintingPreference QTextCharFormat::fontHintingPreference() const
extern "C" Q_DECL_EXPORT
QFont::HintingPreference ritual_ZNK15QTextCharFormat21fontHintingPreferenceEv(
    const QTextCharFormat *self) {
  return self->fontHintingPreference();
}

//  void QTextCharFormat::setFontFeatures(const QMap<QFont::Tag, quint32>
//      &fontFeatures)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QTextCharFormat15setFontFeaturesERK4QMapIN5QFont3TagEjE(
    QTextCharFormat *self,
    const QMap<QFont::Tag, quint32> *fontFeatures) {
  self->setFontFeatures(*fontFeatures);
}

//  QMap<QFont::Tag, quint32> QTextCharFormat::fontFeatures() const
extern "C" Q_DECL_EXPORT
QMap<QFont::Tag, quint32> *ritual_ZNK15QTextCharFormat12fontFeaturesEv(
    const QTextCharFormat *self) {
  return new QMap<QFont::Tag, quint32>(self->fontFeatures());
}

//  void QTextCharFormat::setFontVariableAxes(const QMap<QFont::Tag, float>
//      &fontVariableAxes)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QTextCharFormat19setFontVariableAxesERK4QMapIN5QFont3TagEfE(
    QTextCharFormat *self,
    const QMap<QFont::Tag, float> *fontVariableAxes) {
  self->setFontVariableAxes(*fontVariableAxes);
}

//  QMap<QFont::Tag, float> QTextCharFormat::fontVariableAxes() const
extern "C" Q_DECL_EXPORT
QMap<QFont::Tag, float> *ritual_ZNK15QTextCharFormat16fontVariableAxesEv(
    const QTextCharFormat *self) {
  return new QMap<QFont::Tag, float>(self->fontVariableAxes());
}

//  void QTextCharFormat::setFontKerning(bool enable)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QTextCharFormat14setFontKerningEb(
    QTextCharFormat *self,
    bool enable) {
  self->setFontKerning(enable);
}

//  bool QTextCharFormat::fontKerning() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15QTextCharFormat11fontKerningEv(
    const QTextCharFormat *self) {
  return self->fontKerning();
}

//  void QTextCharFormat::setUnderlineStyle(UnderlineStyle style)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QTextCharFormat17setUnderlineStyleENS_14UnderlineStyleE(
    QTextCharFormat *self,
    QTextCharFormat::UnderlineStyle style) {
  self->setUnderlineStyle(style);
}

//  UnderlineStyle QTextCharFormat::underlineStyle() const
extern "C" Q_DECL_EXPORT
QTextCharFormat::UnderlineStyle ritual_ZNK15QTextCharFormat14underlineStyleEv(
    const QTextCharFormat *self) {
  return self->underlineStyle();
}

//  void QTextCharFormat::setVerticalAlignment(VerticalAlignment alignment)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QTextCharFormat20setVerticalAlignmentENS_17VerticalAlignmentE(
    QTextCharFormat *self,
    QTextCharFormat::VerticalAlignment alignment) {
  self->setVerticalAlignment(alignment);
}

//  VerticalAlignment QTextCharFormat::verticalAlignment() const
extern "C" Q_DECL_EXPORT
QTextCharFormat::VerticalAlignment ritual_ZNK15QTextCharFormat17verticalAlignmentEv(
    const QTextCharFormat *self) {
  return self->verticalAlignment();
}

//  void QTextCharFormat::setTextOutline(const QPen &pen)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QTextCharFormat14setTextOutlineERK4QPen(
    QTextCharFormat *self,
    const QPen *pen) {
  self->setTextOutline(*pen);
}

//  QPen QTextCharFormat::textOutline() const
extern "C" Q_DECL_EXPORT
QPen *ritual_ZNK15QTextCharFormat11textOutlineEv(
    const QTextCharFormat *self) {
  return new QPen(self->textOutline());
}

//  void QTextCharFormat::setToolTip(const QString &tip)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QTextCharFormat10setToolTipERK7QString(
    QTextCharFormat *self,
    const QString *tip) {
  self->setToolTip(*tip);
}

//  QString QTextCharFormat::toolTip() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK15QTextCharFormat7toolTipEv(const QTextCharFormat *self) {
  return new QString(self->toolTip());
}

//  void QTextCharFormat::setSuperScriptBaseline(qreal baseline)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QTextCharFormat22setSuperScriptBaselineEd(
    QTextCharFormat *self,
    qreal baseline) {
  self->setSuperScriptBaseline(baseline);
}

//  qreal QTextCharFormat::superScriptBaseline() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK15QTextCharFormat19superScriptBaselineEv(
    const QTextCharFormat *self) {
  return self->superScriptBaseline();
}

//  void QTextCharFormat::setSubScriptBaseline(qreal baseline)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QTextCharFormat20setSubScriptBaselineEd(
    QTextCharFormat *self,
    qreal baseline) {
  self->setSubScriptBaseline(baseline);
}

//  qreal QTextCharFormat::subScriptBaseline() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK15QTextCharFormat17subScriptBaselineEv(
    const QTextCharFormat *self) {
  return self->subScriptBaseline();
}

//  void QTextCharFormat::setBaselineOffset(qreal baseline)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QTextCharFormat17setBaselineOffsetEd(
    QTextCharFormat *self,
    qreal baseline) {
  self->setBaselineOffset(baseline);
}

//  qreal QTextCharFormat::baselineOffset() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK15QTextCharFormat14baselineOffsetEv(
    const QTextCharFormat *self) {
  return self->baselineOffset();
}

//  void QTextCharFormat::setAnchor(bool anchor)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QTextCharFormat9setAnchorEb(
    QTextCharFormat *self,
    bool anchor) {
  self->setAnchor(anchor);
}

//  bool QTextCharFormat::isAnchor() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15QTextCharFormat8isAnchorEv(const QTextCharFormat *self) {
  return self->isAnchor();
}

//  void QTextCharFormat::setAnchorHref(const QString &value)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QTextCharFormat13setAnchorHrefERK7QString(
    QTextCharFormat *self,
    const QString *value) {
  self->setAnchorHref(*value);
}

//  QString QTextCharFormat::anchorHref() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK15QTextCharFormat10anchorHrefEv(
    const QTextCharFormat *self) {
  return new QString(self->anchorHref());
}

//  void QTextCharFormat::setAnchorNames(const QStringList &names)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QTextCharFormat14setAnchorNamesERK5QListI7QStringE(
    QTextCharFormat *self,
    const QList<QString> *names) {
  self->setAnchorNames(*names);
}

//  QStringList QTextCharFormat::anchorNames() const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZNK15QTextCharFormat11anchorNamesEv(
    const QTextCharFormat *self) {
  return new QList<QString>(self->anchorNames());
}

//  void QTextCharFormat::setTableCellRowSpan(int tableCellRowSpan)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QTextCharFormat19setTableCellRowSpanEi(
    QTextCharFormat *self,
    int tableCellRowSpan) {
  self->setTableCellRowSpan(tableCellRowSpan);
}

//  int QTextCharFormat::tableCellRowSpan() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK15QTextCharFormat16tableCellRowSpanEv(
    const QTextCharFormat *self) {
  return self->tableCellRowSpan();
}

//  void QTextCharFormat::setTableCellColumnSpan(int tableCellColumnSpan)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QTextCharFormat22setTableCellColumnSpanEi(
    QTextCharFormat *self,
    int tableCellColumnSpan) {
  self->setTableCellColumnSpan(tableCellColumnSpan);
}

//  int QTextCharFormat::tableCellColumnSpan() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK15QTextCharFormat19tableCellColumnSpanEv(
    const QTextCharFormat *self) {
  return self->tableCellColumnSpan();
}

//  QTextCharFormat::QTextCharFormat(const QTextFormat &fmt)
extern "C" Q_DECL_EXPORT
QTextCharFormat *ritual_ZN15QTextCharFormatC1ERK11QTextFormat(
    const QTextFormat *fmt) {
  return new QTextCharFormat(*fmt);
}

//  QDataStream &operator<<(QDataStream &a0, const QTextCharFormat &a1)
extern "C" Q_DECL_EXPORT
QDataStream *ritual_ZlsR11QDataStreamRK15QTextCharFormat(
    QDataStream *a0,
    const QTextCharFormat *a1) {
  return &(operator<<(*a0, *a1));
}

//  QDataStream &operator>>(QDataStream &a0, QTextCharFormat &a1)
extern "C" Q_DECL_EXPORT
QDataStream *ritual_ZrsR11QDataStreamR15QTextCharFormat(
    QDataStream *a0,
    QTextCharFormat *a1) {
  return &(operator>>(*a0, *a1));
}

//  QTextCharFormat::~QTextCharFormat()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QTextCharFormatD1Ev(QTextCharFormat *self) {
  delete self;
}

//  a QMap<QFont::Tag, quint32> a ritual of QTextCharFormat gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QTextCharFormat__QMap_QFont_Tag_quint32(
    QMap<QFont::Tag, quint32> *self) {
  delete self;
}

//  a QMap<QFont::Tag, float> a ritual of QTextCharFormat gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QTextCharFormat__QMap_QFont_Tag_float(
    QMap<QFont::Tag, float> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QTextCharFormat::QTextCharFormat(const QTextCharFormat &other)
extern "C" Q_DECL_EXPORT
QTextCharFormat *ritual_ZN15QTextCharFormatC1ERKS_(
    const QTextCharFormat *other) {
  return new QTextCharFormat(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QList<QTextCharFormat>::QList()
extern "C" Q_DECL_EXPORT
QList<QTextCharFormat> *ritual_list_make_QTextCharFormat() {
  return new QList<QTextCharFormat>();
}

//  void QList<QTextCharFormat>::append(const QTextCharFormat &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QTextCharFormat(
    QList<QTextCharFormat> *self,
    const QTextCharFormat *element) {
  self->append(*element);
}

//  qsizetype QList<QTextCharFormat>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QTextCharFormat(
    const QList<QTextCharFormat> *self) {
  return self->size();
}

//  const QTextCharFormat &QList<QTextCharFormat>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QTextCharFormat *ritual_list_at_QTextCharFormat(
    const QList<QTextCharFormat> *self,
    long long index) {
  return new QTextCharFormat(self->at(index));
}

//  QList<QTextCharFormat>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QTextCharFormat(QList<QTextCharFormat> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>

//  QMap<QDate, QTextCharFormat>: QMap<QDate, QTextCharFormat>()
extern "C" Q_DECL_EXPORT
QMap<QDate, QTextCharFormat> *ritual_map_make_QMap_QDate_QTextCharFormat() {
  return new QMap<QDate, QTextCharFormat>();
}

//  QMap<QDate, QTextCharFormat>: insert(const Key &key, const T &value)
extern "C" Q_DECL_EXPORT
void ritual_map_put_QMap_QDate_QTextCharFormat(
    QMap<QDate, QTextCharFormat> *self,
    const QDate *key,
    const QTextCharFormat *value) {
  self->insert(*key, *value);
}

//  QMap<QDate, QTextCharFormat>: size() const
extern "C" Q_DECL_EXPORT
long long ritual_map_size_QMap_QDate_QTextCharFormat(
    const QMap<QDate, QTextCharFormat> *self) {
  return self->size();
}

//  QMap<QDate, QTextCharFormat>: the key at a place
extern "C" Q_DECL_EXPORT
QDate *ritual_map_key_QMap_QDate_QTextCharFormat(
    const QMap<QDate, QTextCharFormat> *self,
    long long index) {
  return new QDate(*std::next(self->keyBegin(), index));
}

//  QMap<QDate, QTextCharFormat>: the value at a place
extern "C" Q_DECL_EXPORT
QTextCharFormat *ritual_map_value_QMap_QDate_QTextCharFormat(
    const QMap<QDate, QTextCharFormat> *self,
    long long index) {
  return new QTextCharFormat(*std::next(self->constBegin(), index));
}

//  QMap<QDate, QTextCharFormat>: contains(const Key &key) const
extern "C" Q_DECL_EXPORT
bool ritual_map_has_QMap_QDate_QTextCharFormat(
    const QMap<QDate, QTextCharFormat> *self,
    const QDate *key) {
  return self->contains(*key);
}

//  QMap<QDate, QTextCharFormat>: value(const Key &key) const
extern "C" Q_DECL_EXPORT
QTextCharFormat *ritual_map_get_QMap_QDate_QTextCharFormat(
    const QMap<QDate, QTextCharFormat> *self,
    const QDate *key) {
  return new QTextCharFormat(self->value(*key));
}

//  QMap<QDate, QTextCharFormat>: ~QMap()
extern "C" Q_DECL_EXPORT
void ritual_map_drop_QMap_QDate_QTextCharFormat(
    QMap<QDate, QTextCharFormat> *self) {
  delete self;
}

//  Written by hand on 2026-12-07: the rituals of Qt's QMap<QFont::Tag,
//  quint32> and QMap<QFont::Tag, float>, the maps
//  'QTextCharFormat::fontFeatures()' and
//  'QTextCharFormat::fontVariableAxes()' give and their setters take, for
//  the cute "QMap[QFont.Tag, 'quint32']" and "QMap[QFont.Tag, 'float']".
//  RitualGenerator's MapExpert writes none for a key of a class Qt writes
//  inside another (QFont::Tag). A key crosses as the address of a
//  QFont::Tag, a new one going back; a value as its number, a quint32 as
//  'unsigned int', which is as wide everywhere.
#include <QtCore/qmetatype.h>
#include <iterator>

//  QMap<QFont::Tag, quint32>: QMap<QFont::Tag, quint32>()
extern "C" Q_DECL_EXPORT
QMap<QFont::Tag, quint32> *ritual_cute_map_make_QMap_QFont__Tag_quint32() {
  return new QMap<QFont::Tag, quint32>();
}

//  QMap<QFont::Tag, quint32>: insert(const Key &key, const T &value)
extern "C" Q_DECL_EXPORT
void ritual_cute_map_put_QMap_QFont__Tag_quint32(
    QMap<QFont::Tag, quint32> *self,
    const QFont::Tag *key,
    unsigned int value) {
  self->insert(*key, quint32(value));
}

//  QMap<QFont::Tag, quint32>: size() const
extern "C" Q_DECL_EXPORT
long long ritual_cute_map_size_QMap_QFont__Tag_quint32(
    const QMap<QFont::Tag, quint32> *self) {
  return self->size();
}

//  QMap<QFont::Tag, quint32>: the key at a place
extern "C" Q_DECL_EXPORT
QFont::Tag *ritual_cute_map_key_QMap_QFont__Tag_quint32(
    const QMap<QFont::Tag, quint32> *self,
    long long index) {
  return new QFont::Tag(*std::next(self->keyBegin(), index));
}

//  QMap<QFont::Tag, quint32>: the value at a place
extern "C" Q_DECL_EXPORT
unsigned int ritual_cute_map_value_QMap_QFont__Tag_quint32(
    const QMap<QFont::Tag, quint32> *self,
    long long index) {
  return *std::next(self->constBegin(), index);
}

//  QMap<QFont::Tag, quint32>: contains(const Key &key) const
extern "C" Q_DECL_EXPORT
bool ritual_cute_map_has_QMap_QFont__Tag_quint32(
    const QMap<QFont::Tag, quint32> *self,
    const QFont::Tag *key) {
  return self->contains(*key);
}

//  QMap<QFont::Tag, quint32>: value(const Key &key) const
extern "C" Q_DECL_EXPORT
unsigned int ritual_cute_map_get_QMap_QFont__Tag_quint32(
    const QMap<QFont::Tag, quint32> *self,
    const QFont::Tag *key) {
  return self->value(*key);
}

//  QMap<QFont::Tag, quint32>: ~QMap()
extern "C" Q_DECL_EXPORT
void ritual_cute_map_drop_QMap_QFont__Tag_quint32(
    QMap<QFont::Tag, quint32> *self) {
  delete self;
}

//  the QMetaType of QMap<QFont::Tag, quint32>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_cute_map_meta_type_QMap_QFont__Tag_quint32() {
  return new QMetaType(QMetaType::fromType<QMap<QFont::Tag, quint32>>());
}

//  the QMetaAssociation of QMap<QFont::Tag, quint32>, as
//      QMetaAssociation::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaAssociation *
ritual_cute_map_meta_association_QMap_QFont__Tag_quint32() {
  return new QMetaAssociation(
      QMetaAssociation::fromContainer<QMap<QFont::Tag, quint32>>());
}

//  QMap<QFont::Tag, float>: QMap<QFont::Tag, float>()
extern "C" Q_DECL_EXPORT
QMap<QFont::Tag, float> *ritual_cute_map_make_QMap_QFont__Tag_float() {
  return new QMap<QFont::Tag, float>();
}

//  QMap<QFont::Tag, float>: insert(const Key &key, const T &value)
extern "C" Q_DECL_EXPORT
void ritual_cute_map_put_QMap_QFont__Tag_float(
    QMap<QFont::Tag, float> *self,
    const QFont::Tag *key,
    float value) {
  self->insert(*key, float(value));
}

//  QMap<QFont::Tag, float>: size() const
extern "C" Q_DECL_EXPORT
long long ritual_cute_map_size_QMap_QFont__Tag_float(
    const QMap<QFont::Tag, float> *self) {
  return self->size();
}

//  QMap<QFont::Tag, float>: the key at a place
extern "C" Q_DECL_EXPORT
QFont::Tag *ritual_cute_map_key_QMap_QFont__Tag_float(
    const QMap<QFont::Tag, float> *self,
    long long index) {
  return new QFont::Tag(*std::next(self->keyBegin(), index));
}

//  QMap<QFont::Tag, float>: the value at a place
extern "C" Q_DECL_EXPORT
float ritual_cute_map_value_QMap_QFont__Tag_float(
    const QMap<QFont::Tag, float> *self,
    long long index) {
  return *std::next(self->constBegin(), index);
}

//  QMap<QFont::Tag, float>: contains(const Key &key) const
extern "C" Q_DECL_EXPORT
bool ritual_cute_map_has_QMap_QFont__Tag_float(
    const QMap<QFont::Tag, float> *self,
    const QFont::Tag *key) {
  return self->contains(*key);
}

//  QMap<QFont::Tag, float>: value(const Key &key) const
extern "C" Q_DECL_EXPORT
float ritual_cute_map_get_QMap_QFont__Tag_float(
    const QMap<QFont::Tag, float> *self,
    const QFont::Tag *key) {
  return self->value(*key);
}

//  QMap<QFont::Tag, float>: ~QMap()
extern "C" Q_DECL_EXPORT
void ritual_cute_map_drop_QMap_QFont__Tag_float(
    QMap<QFont::Tag, float> *self) {
  delete self;
}

//  the QMetaType of QMap<QFont::Tag, float>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_cute_map_meta_type_QMap_QFont__Tag_float() {
  return new QMetaType(QMetaType::fromType<QMap<QFont::Tag, float>>());
}

//  the QMetaAssociation of QMap<QFont::Tag, float>, as
//      QMetaAssociation::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaAssociation *ritual_cute_map_meta_association_QMap_QFont__Tag_float() {
  return new QMetaAssociation(
      QMetaAssociation::fromContainer<QMap<QFont::Tag, float>>());
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  the QMetaType of QTextCharFormat, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QTextCharFormat() {
  return new QMetaType(QMetaType::fromType<QTextCharFormat>());
}

//  the QMetaType of QList<QTextCharFormat>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QTextCharFormat() {
  return new QMetaType(QMetaType::fromType<QList<QTextCharFormat>>());
}

//  the QMetaSequence of QList<QTextCharFormat>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QTextCharFormat() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QTextCharFormat>>());
}

//  the QMetaType of QMap<QDate, QTextCharFormat>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_map_meta_type_QMap_QDate_QTextCharFormat() {
  return new QMetaType(QMetaType::fromType<QMap<QDate, QTextCharFormat>>());
}

//  the QMetaAssociation of QMap<QDate, QTextCharFormat>, as
//      QMetaAssociation::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaAssociation *ritual_map_meta_association_QMap_QDate_QTextCharFormat() {
  return new QMetaAssociation(QMetaAssociation::fromContainer<QMap<QDate, QTextCharFormat>>());
}
