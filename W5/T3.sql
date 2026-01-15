SELECT
    artist.name AS name,
    SUM(album.tracks) as total_tracks
FROM artist
JOIN album ON artist.id = album.artist_id
GROUP BY artist.name
ORDER BY name ASC;