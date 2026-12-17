//  Written by hand on 2026-12-17, whole, and kept by hand; see
//  bin/dev_tooling/by_hand.txt. Qt declares QTextEngine in
//  QtGui/private/qtextengine_p.h. Each ritual is on a public
//  function or a public member of the class alone.
#include <QtGui/qtextlayout.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qtextengine_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qcoreapplication.h>
#include <QtCore/qline.h>
#include <QtCore/qlist.h>
#include <QtCore/qpoint.h>
#include <QtCore/qstring.h>
#include <QtGui/qfont.h>
#include <QtGui/qpainter.h>
#include <QtGui/qrawfont.h>
#include <QtGui/qtextcursor.h>
#include <QtGui/qtextobject.h>
#include <QtGui/qtextoption.h>

//  bool QTextEngine::isRightToLeft() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_text_engine_is_right_to_left(const QTextEngine *self) {
  return self->isRightToLeft();
}

//  void QTextEngine::validate() const
extern "C" Q_DECL_EXPORT
void ritual_cute_text_engine_validate(const QTextEngine *self) {
  self->validate();
}

//  void QTextEngine::itemize() const
extern "C" Q_DECL_EXPORT
void ritual_cute_text_engine_itemize(const QTextEngine *self) {
  self->itemize();
}

//  void QTextEngine::invalidate()
extern "C" Q_DECL_EXPORT
void ritual_cute_text_engine_invalidate(QTextEngine *self) {
  self->invalidate();
}

//  void QTextEngine::clearLineData()
extern "C" Q_DECL_EXPORT
void ritual_cute_text_engine_clear_line_data(QTextEngine *self) {
  self->clearLineData();
}

//  void QTextEngine::freeMemory()
extern "C" Q_DECL_EXPORT
void ritual_cute_text_engine_free_memory(QTextEngine *self) {
  self->freeMemory();
}

//  QFixed QTextEngine::width(int charFrom, int numChars) const
extern "C" Q_DECL_EXPORT
double ritual_cute_text_engine_width(
    const QTextEngine *self,
    int charFrom,
    int numChars) {
  return self->width(charFrom, numChars).toReal();
}

//  QFont QTextEngine::font() const
extern "C" Q_DECL_EXPORT
QFont *ritual_cute_text_engine_font(const QTextEngine *self) {
  return new QFont(self->font());
}

//  int QTextEngine::findItem(int strPos, int firstItem) const
extern "C" Q_DECL_EXPORT
int ritual_cute_text_engine_find_item(
    const QTextEngine *self,
    int strPos,
    int firstItem) {
  return self->findItem(strPos, firstItem);
}

//  void QTextEngine::setPreeditArea(int position, const QString &text)
extern "C" Q_DECL_EXPORT
void ritual_cute_text_engine_set_preedit_area(
    QTextEngine *self,
    int position,
    const QString *text) {
  self->setPreeditArea(position, *text);
}

//  int QTextEngine::preeditAreaPosition() const
extern "C" Q_DECL_EXPORT
int ritual_cute_text_engine_preedit_area_position(const QTextEngine *self) {
  return self->preeditAreaPosition();
}

//  QString QTextEngine::preeditAreaText() const
extern "C" Q_DECL_EXPORT
QString *ritual_cute_text_engine_preedit_area_text(const QTextEngine *self) {
  return new QString(self->preeditAreaText());
}

//  bool QTextEngine::hasFormats() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_text_engine_has_formats(const QTextEngine *self) {
  return self->hasFormats();
}

//  QList<QTextLayout::FormatRange> QTextEngine::formats() const
extern "C" Q_DECL_EXPORT
QList<QTextLayout::FormatRange> *ritual_cute_text_engine_formats(
    const QTextEngine *self) {
  return new QList<QTextLayout::FormatRange>(self->formats());
}

//  void QTextEngine::setFormats(const QList<QTextLayout::FormatRange>
//      &formats)
extern "C" Q_DECL_EXPORT
void ritual_cute_text_engine_set_formats(
    QTextEngine *self,
    const QList<QTextLayout::FormatRange> *formats) {
  self->setFormats(*formats);
}

//  bool QTextEngine::visualCursorMovement() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_text_engine_visual_cursor_movement(
    const QTextEngine *self) {
  return self->visualCursorMovement();
}

//  int QTextEngine::previousLogicalPosition(int oldPos) const
extern "C" Q_DECL_EXPORT
int ritual_cute_text_engine_previous_logical_position(
    const QTextEngine *self,
    int oldPos) {
  return self->previousLogicalPosition(oldPos);
}

//  int QTextEngine::nextLogicalPosition(int oldPos) const
extern "C" Q_DECL_EXPORT
int ritual_cute_text_engine_next_logical_position(
    const QTextEngine *self,
    int oldPos) {
  return self->nextLogicalPosition(oldPos);
}

//  int QTextEngine::lineNumberForTextPosition(int pos)
extern "C" Q_DECL_EXPORT
int ritual_cute_text_engine_line_number_for_text_position(
    QTextEngine *self,
    int pos) {
  return self->lineNumberForTextPosition(pos);
}

//  int QTextEngine::positionAfterVisualMovement(int oldPos,
//      QTextCursor::MoveOperation op)
extern "C" Q_DECL_EXPORT
int ritual_cute_text_engine_position_after_visual_movement(
    QTextEngine *self,
    int oldPos,
    int op) {
  return self->positionAfterVisualMovement(
      oldPos, static_cast<QTextCursor::MoveOperation>(op));
}

//  QString QTextEngine::elidedText(Qt::TextElideMode mode, QFixed width, int
//      flags, int from, int count) const
extern "C" Q_DECL_EXPORT
QString *ritual_cute_text_engine_elided_text(
    const QTextEngine *self,
    int mode,
    double width,
    int flags,
    int from,
    int count) {
  return new QString(self->elidedText(
      static_cast<Qt::TextElideMode>(mode), QFixed::fromReal(width),
      flags, from, count));
}

//  void QTextEngine::enableDelayDecorations(bool enable)
extern "C" Q_DECL_EXPORT
void ritual_cute_text_engine_enable_delay_decorations(
    QTextEngine *self,
    bool enable) {
  self->enableDelayDecorations(enable);
}

//  void QTextEngine::addUnderline(QPainter *painter, const QLineF &line)
extern "C" Q_DECL_EXPORT
void ritual_cute_text_engine_add_underline(
    QTextEngine *self,
    QPainter *painter,
    const QLineF *line) {
  self->addUnderline(painter, *line);
}

//  void QTextEngine::addStrikeOut(QPainter *painter, const QLineF &line)
extern "C" Q_DECL_EXPORT
void ritual_cute_text_engine_add_strike_out(
    QTextEngine *self,
    QPainter *painter,
    const QLineF *line) {
  self->addStrikeOut(painter, *line);
}

//  void QTextEngine::addOverline(QPainter *painter, const QLineF &line)
extern "C" Q_DECL_EXPORT
void ritual_cute_text_engine_add_overline(
    QTextEngine *self,
    QPainter *painter,
    const QLineF *line) {
  self->addOverline(painter, *line);
}

//  void QTextEngine::drawDecorations(QPainter *painter)
extern "C" Q_DECL_EXPORT
void ritual_cute_text_engine_draw_decorations(
    QTextEngine *self,
    QPainter *painter) {
  self->drawDecorations(painter);
}

//  void QTextEngine::clearDecorations()
extern "C" Q_DECL_EXPORT
void ritual_cute_text_engine_clear_decorations(QTextEngine *self) {
  self->clearDecorations();
}

//  void QTextEngine::adjustUnderlines()
extern "C" Q_DECL_EXPORT
void ritual_cute_text_engine_adjust_underlines(QTextEngine *self) {
  self->adjustUnderlines();
}

//  QString QTextEngine::text
extern "C" Q_DECL_EXPORT
QString *ritual_cute_text_engine_get_text(const QTextEngine *self) {
  return new QString(self->text);
}

//  QRawFont QTextEngine::rawFont
extern "C" Q_DECL_EXPORT
QRawFont *ritual_cute_text_engine_get_raw_font(const QTextEngine *self) {
  return new QRawFont(self->rawFont);
}

//  QTextBlock QTextEngine::block
extern "C" Q_DECL_EXPORT
QTextBlock *ritual_cute_text_engine_get_block(const QTextEngine *self) {
  return new QTextBlock(self->block);
}

//  QTextOption QTextEngine::option
extern "C" Q_DECL_EXPORT
QTextOption *ritual_cute_text_engine_get_option(const QTextEngine *self) {
  return new QTextOption(self->option);
}

//  QFixed QTextEngine::minWidth
extern "C" Q_DECL_EXPORT
double ritual_cute_text_engine_get_min_width(const QTextEngine *self) {
  return self->minWidth.toReal();
}

//  QFixed QTextEngine::maxWidth
extern "C" Q_DECL_EXPORT
double ritual_cute_text_engine_get_max_width(const QTextEngine *self) {
  return self->maxWidth.toReal();
}

//  QPointF QTextEngine::position
extern "C" Q_DECL_EXPORT
QPointF *ritual_cute_text_engine_get_position(const QTextEngine *self) {
  return new QPointF(self->position);
}

//  uint QTextEngine::useRawFont
extern "C" Q_DECL_EXPORT
bool ritual_cute_text_engine_get_use_raw_font(const QTextEngine *self) {
  return self->useRawFont;
}

//  uint QTextEngine::ignoreBidi : 1
extern "C" Q_DECL_EXPORT
bool ritual_cute_text_engine_get_ignore_bidi(const QTextEngine *self) {
  return self->ignoreBidi;
}

//  uint QTextEngine::ignoreBidi : 1, set
extern "C" Q_DECL_EXPORT
void ritual_cute_text_engine_set_ignore_bidi(QTextEngine *self, bool value) {
  self->ignoreBidi = value;
}

//  uint QTextEngine::cacheGlyphs : 1
extern "C" Q_DECL_EXPORT
bool ritual_cute_text_engine_get_cache_glyphs(const QTextEngine *self) {
  return self->cacheGlyphs;
}

//  uint QTextEngine::cacheGlyphs : 1, set
extern "C" Q_DECL_EXPORT
void ritual_cute_text_engine_set_cache_glyphs(
    QTextEngine *self,
    bool value) {
  self->cacheGlyphs = value;
}

//  uint QTextEngine::forceJustification : 1
extern "C" Q_DECL_EXPORT
bool ritual_cute_text_engine_get_force_justification(
    const QTextEngine *self) {
  return self->forceJustification;
}

//  uint QTextEngine::forceJustification : 1, set
extern "C" Q_DECL_EXPORT
void ritual_cute_text_engine_set_force_justification(
    QTextEngine *self,
    bool value) {
  self->forceJustification = value;
}

//  uint QTextEngine::visualMovement : 1
extern "C" Q_DECL_EXPORT
bool ritual_cute_text_engine_get_visual_movement(const QTextEngine *self) {
  return self->visualMovement;
}

//  uint QTextEngine::visualMovement : 1, set
extern "C" Q_DECL_EXPORT
void ritual_cute_text_engine_set_visual_movement(
    QTextEngine *self,
    bool value) {
  self->visualMovement = value;
}

//  uint QTextEngine::delayDecorations : 1
extern "C" Q_DECL_EXPORT
bool ritual_cute_text_engine_get_delay_decorations(const QTextEngine *self) {
  return self->delayDecorations;
}

//  uint QTextEngine::delayDecorations : 1, set
extern "C" Q_DECL_EXPORT
void ritual_cute_text_engine_set_delay_decorations(
    QTextEngine *self,
    bool value) {
  self->delayDecorations = value;
}

//  glyph_metrics_t QTextEngine::boundingBox(int from, int len) const, and
//  tightBoundingBox, its six numbers into memory of Python: false where
//  nothing is there to draw, so that the box has no place
static bool cuteTextEngineBox(const glyph_metrics_t &box, double *out) {
  out[0] = box.x.toReal();
  out[1] = box.y.toReal();
  out[2] = box.width.toReal();
  out[3] = box.height.toReal();
  out[4] = box.xoff.toReal();
  out[5] = box.yoff.toReal();
  return box.isValid();
}

//  glyph_metrics_t QTextEngine::boundingBox(int from, int len) const
extern "C" Q_DECL_EXPORT
bool ritual_cute_text_engine_bounding_box(
    const QTextEngine *self,
    int from,
    int len,
    double *out) {
  return cuteTextEngineBox(self->boundingBox(from, len), out);
}

//  glyph_metrics_t QTextEngine::tightBoundingBox(int from, int len) const
extern "C" Q_DECL_EXPORT
bool ritual_cute_text_engine_tight_bounding_box(
    const QTextEngine *self,
    int from,
    int len,
    double *out) {
  return cuteTextEngineBox(self->tightBoundingBox(from, len), out);
}

//  how many letters of C++ the text has that all positions are counted in:
//  with what is being typed put in, and that of the block for one of a
//  document
extern "C" Q_DECL_EXPORT
int ritual_cute_text_engine_text_length(const QTextEngine *self) {
  self->itemize();
  return int(self->layoutData->string.size());
}

//  const QCharAttributes *QTextEngine::attributes() const, the eight bits of
//  each of the first 'count' into one byte of Python's memory, the first
//  declared the lowest; false where Qt had no memory for them
extern "C" Q_DECL_EXPORT
bool ritual_cute_text_engine_attributes(
    const QTextEngine *self,
    unsigned char *out,
    int count) {
  const QCharAttributes *all = self->attributes();
  if (!all)
    return false;
  for (int i = 0; i < count; ++i) {
    const QCharAttributes &one = all[i];
    out[i] = static_cast<unsigned char>(
        one.graphemeBoundary | one.wordBreak << 1
        | one.sentenceBoundary << 2 | one.lineBreak << 3
        | one.whiteSpace << 4 | one.wordStart << 5
        | one.wordEnd << 6 | one.mandatoryBreak << 7);
  }
  return true;
}

//  static void QTextEngine::bidiReorder(int numRuns, const quint8 *levels,
//      int *visualOrder)
extern "C" Q_DECL_EXPORT
void ritual_cute_text_engine_bidi_reorder(
    int numRuns,
    const quint8 *levels,
    int *visualOrder) {
  QTextEngine::bidiReorder(numRuns, levels, visualOrder);
}

//  int QTextEngine::length(int item) const, and -1 where there is no such
//  piece of the text, which Qt reads past its list for
extern "C" Q_DECL_EXPORT
int ritual_cute_text_engine_length(const QTextEngine *self, int item) {
  self->itemize();
  if (item < 0 || item >= self->layoutData->items.size())
    return -1;
  return self->length(item);
}

//  QFixed QTextEngine::calculateTabWidth(int index, QFixed x) const, into
//  'out'; false where there is no such piece of the text
extern "C" Q_DECL_EXPORT
bool ritual_cute_text_engine_calculate_tab_width(
    const QTextEngine *self,
    int index,
    double x,
    double *out) {
  self->itemize();
  if (index < 0 || index >= self->layoutData->items.size())
    return false;
  *out = self->calculateTabWidth(index, QFixed::fromReal(x)).toReal();
  return true;
}

//  bool QTextEngine::atWordSeparator(int position) const, as 0 or 1, and -1
//  where there is no letter: Qt reads the text without a look
extern "C" Q_DECL_EXPORT
int ritual_cute_text_engine_at_word_separator(
    const QTextEngine *self,
    int position) {
  self->itemize();
  if (position < 0 || position >= self->layoutData->string.size())
    return -1;
  return self->atWordSeparator(position) ? 1 : 0;
}

//  how many letters a line has: -2 where there is no such line, -1 where it
//  has no width yet
extern "C" Q_DECL_EXPORT
int ritual_cute_text_engine_line_length(const QTextEngine *self, int line) {
  if (line < 0 || line >= self->lines.size())
    return -2;
  const int out = self->lines.at(line).length;
  return out < 0 ? -1 : out;
}

//  std::vector<int> QTextEngine::insertionPointsForLine(int lineNum), as a
//  list of Qt. Only for a line 'ritual_cute_text_engine_line_length' knows
extern "C" Q_DECL_EXPORT
QList<int> *ritual_cute_text_engine_insertion_points_for_line(
    QTextEngine *self,
    int lineNum) {
  const std::vector<int> points = self->insertionPointsForLine(lineNum);
  return new QList<int>(points.begin(), points.end());
}

//  What QTextLayout asks of its engine before a function of Qt that reads
//  it without a look: 1 where the engine has the text split, as between
//  'beginLayout' and 'endLayout'; 2 where the last line has no width yet; 4
//  where the text is empty and there is no application to say which way the
//  keyboard writes
extern "C" Q_DECL_EXPORT
int ritual_cute_text_engine_state(const QTextEngine *self) {
  int out = self->layoutData ? 1 : 0;
  if (!self->lines.isEmpty() && self->lines.last().length < 0)
    out |= 2;
  if (!QCoreApplication::instance()) {
    self->itemize();
    if (self->layoutData->string.isEmpty())
      out |= 4;
  }
  return out;
}
